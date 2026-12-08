// Démarage du web socket avec le serveur python pour faire jouer des partis avec l'ia

const socket = new WebSocket("ws://localhost:8000/ws/snake");

//Connexion avec le serveur python
socket.onopen = () => {
  console.log("Connexion avec le serveur python établie");
  socket.send("STEP");
};

//Python nous renvois une réponses, si ce n'est pas une erreur on peut alors jouer le coup qui nous a été renvoyé
socket.onmessage = (event) => {
  //Faire jouer une partie
  const data = JSON.parse(event.data);
  console.log(data);
};
