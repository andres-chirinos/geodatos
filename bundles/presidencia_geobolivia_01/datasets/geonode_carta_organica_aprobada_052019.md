---
type: "Dataset"
title: "Carta Orgánica y Estatuto Autonómico Aprobado Mayo 2019_ Bolivia"
description: "El mapa muestra los 6 municipios que aprobaron sus cartas orgánicas y estatuto autonómico después del referendo autonómico y son: Alcalá, Cajuata, Chuquihuta, Mairana y San Juan aprobaron sus cartas y Salinas de Garcí Mendoza su estatuto. Las cartas orgánicas municipales son un mandato directo de v…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_aprobada_052019/metadata.json"
    title: "Metadatos de geonode:carta_organica_aprobada_052019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_aprobada_052019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Carta Orgánica y Estatuto Autonómico Aprobado Mayo 2019_ Bolivia"
    alt_label:
      - "geonode:carta_organica_aprobada_052019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 247653
      sha256: "01656e18d848592820e07162d36bda74ed487e8f6cb7097e0191d55e62c2d3af"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 468647
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63296
      sha256: "5d2ee8d8fb8847fad79f2ca66c6ad0ed6c8a2c9b3af6a09a256b84903a12f4b6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_aprobada_052019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_aprobada_052019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_aprobada_052019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.088142, -19.88671, -63.789971, -16.265456]
---

# Carta Orgánica y Estatuto Autonómico Aprobado Mayo 2019_ Bolivia

El mapa muestra los 6 municipios que aprobaron sus cartas orgánicas y estatuto autonómico después del referendo autonómico y son: Alcalá, Cajuata, Chuquihuta, Mairana y San Juan aprobaron sus cartas y Salinas de Garcí Mendoza su estatuto. Las cartas orgánicas municipales son un mandato directo de visión y misión para el alcalde, son un pacto o contrato social entre la población y el Gobierno Municipal, las cartas fueron elaboradas con participación de los sectores. Información obtenida del Órgano Electoral Plurinacional de Bolivia.

## Ficha técnica

- **Capa original:** `geonode:carta_organica_aprobada_052019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.088142, -19.88671, -63.789971, -16.265456]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_aprobada_052019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carta_organica_aprobada_052019`).
[^metadata]: Metadatos de geonode:carta_organica_aprobada_052019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_aprobada_052019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carta_organica_aprobada_052019/datapackage.json`).
