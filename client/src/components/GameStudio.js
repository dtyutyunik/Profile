import { FEATURED_GAME, GAME_LEGAL_LINKS } from "../data/games";

function GameStudio({ game = FEATURED_GAME }) {
  return (
    <section className="publisher-shelf game-studio" aria-label="Games">
      <div className="publisher-shelf__header">
        <p>Game Dev Arcade</p>
        <strong>Now building</strong>
      </div>
      <a className="game-studio__cover" href={game.page}>
        <img src={game.image} alt={game.imageAlt} width="960" height="540" />
      </a>
      <h3>{game.title}</h3>
      <p className="game-studio__tagline">{game.tagline}</p>
      <p className="game-studio__text">{game.text}</p>
      <ul className="game-studio__platforms">
        {game.platforms.map((platform) => (
          <li key={platform.label}>
            <b>{platform.label}</b>
            {platform.href ? (
              <a href={platform.href} target="_blank" rel="noreferrer">
                {platform.status} <span aria-hidden="true">↗</span>
              </a>
            ) : (
              <span>{platform.status}</span>
            )}
          </li>
        ))}
      </ul>
      <a className="career-reel__cta game-studio__cta" href={game.page}>
        Visit the game page <span aria-hidden="true">↗</span>
      </a>
      <nav className="game-studio__legal" aria-label="Game policies">
        {GAME_LEGAL_LINKS.map((link) => (
          <a key={link.href} href={link.href}>
            {link.label}
          </a>
        ))}
      </nav>
    </section>
  );
}
export default GameStudio;
