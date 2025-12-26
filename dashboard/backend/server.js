// dashboard/backend/server.js
const express = require('express');
const http = require('http');
const { Server } = require('socket.io');
const { Kafka } = require('kafkajs');

const app = express();
const server = http.createServer(app);
const io = new Server(server, { cors: { origin: "*" } });

const kafka = new Kafka({
  brokers: [process.env.KAFKA_BOOTSTRAP],
  ssl: true,
  sasl: { mechanism: 'plain', username: process.env.KAFKA_KEY, password: process.env.KAFKA_SECRET }
});

const consumer = kafka.consumer({ groupId: 'dashboard-group' });

async function run() {
  await consumer.connect();
  await consumer.subscribe({ topics: ['system-metrics', 'ai-predictions'] });
  
  await consumer.run({
    eachMessage: async ({ topic, message }) => {
      io.emit('new-data', {
        topic,
        payload: JSON.parse(message.value.toString())
      });
    },
  });
}

run();
server.listen(4000, () => console.log('Dashboard backend on port 4000'));