package main

import (
	"fmt"
	"log"

	"github.com/segmentio/kafka-go"
)

func main() {
	r := kafka.NewReader(kafka.ReaderConfig{
		Brokers: []string{"kafka:9092"},
		Topic:   "logs-topic",
		GroupID: "rootlens-group",
	})

	for {
		m, err := r.ReadMessage(nil)
		if err != nil {
			log.Println("Error reading message:", err)
			continue
		}

		processed := processLog(string(m.Value))
		fmt.Println("Processed:", processed)
	}
}

func processLog(log string) string {
	// Simple preprocessing
	return "[PROCESSED] " + log
}