---
type: "Dataset"
title: "Carta Orgánica y Estatuto Autonómico Aprobado Mayo 2019, Bolivia"
description: "Información geoespacial de los 6 municipios que aprobaron sus cartas orgánicas y estatuto autonómico después del referendo autonómico y son: Alcalá, Cajuata, Chuquihuta, Mairana y San Juan aprobaron sus cartas y Salinas de Garcí Mendoza su estatuto. Las cartas orgánicas municipales son un mandato d…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carta_organica_aprobada_052019_7c696c55/metadata.json"
    title: "Metadatos de geonode:carta_organica_aprobada_052019_7c696c55 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carta_organica_aprobada_052019_7c696c55/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Carta Orgánica y Estatuto Autonómico Aprobado Mayo 2019, Bolivia"
    alt_label:
      - "geonode:carta_organica_aprobada_052019_7c696c55"
      - "geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 245398
      sha256: "d85d2bf214d807d77f02da9cb9b6b1a5a7c5f59a59dcd4bb65c3908dedebba8a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 468725
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63296
      sha256: "5d2ee8d8fb8847fad79f2ca66c6ad0ed6c8a2c9b3af6a09a256b84903a12f4b6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carta_organica_aprobada_052019_7c696c55/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carta_organica_aprobada_052019_7c696c55/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carta_organica_aprobada_052019_7c696c55/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.088142, -19.88671, -63.789971, -16.265456]
---

# Carta Orgánica y Estatuto Autonómico Aprobado Mayo 2019, Bolivia

Información geoespacial de los 6 municipios que aprobaron sus cartas orgánicas y estatuto autonómico después del referendo autonómico y son: Alcalá, Cajuata, Chuquihuta, Mairana y San Juan aprobaron sus cartas y Salinas de Garcí Mendoza su estatuto. Las cartas orgánicas municipales son un mandato directo de visión y misión para el alcalde, son un pacto o contrato social entre la población y el Gobierno Municipal, las cartas fueron elaboradas con participación de los sectores. Información obtenida del Órgano Electoral Plurinacional de Bolivia.

## Ficha técnica

- **Capa original:** `geonode:carta_organica_aprobada_052019_7c696c55`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.088142, -19.88671, -63.789971, -16.265456]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carta_organica_aprobada_052019_7c696c55/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_carta_organica_aprobada_052019_7c696c55`).
[^metadata]: Metadatos de geonode:carta_organica_aprobada_052019_7c696c55 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carta_organica_aprobada_052019_7c696c55/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_carta_organica_aprobada_052019_7c696c55/datapackage.json`).
