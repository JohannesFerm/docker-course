FROM golang:latest

WORKDIR /mydir

COPY . .

RUN go build

RUN go test ./...

CMD ["./server"]
