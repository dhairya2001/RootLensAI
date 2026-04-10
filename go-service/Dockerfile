FROM golang:1.23

WORKDIR /app

COPY . .

RUN go mod init rootlens && go get github.com/segmentio/kafka-go

RUN go build -o main .

CMD ["./main"]