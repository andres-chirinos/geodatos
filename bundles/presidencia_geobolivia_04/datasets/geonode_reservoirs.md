---
type: "Dataset"
title: "Reservas de agua para la planta electrica HB_ 2010"
description: "Este mapa representa las reservas de agua destinadas al funcionamiento de las plantas HB (Hidroeléctrica Boliviana S. A.) en temporada de estiaje, fortaleciendo la oferta de energía eléctrica en el Sistema Interconectado Nacional (SIN). Elaborado por el Programa Andino de Formación y de Investigaci…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reservoirs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reservoirs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoirs/metadata.json"
    title: "Metadatos de geonode:reservoirs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoirs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reservas de agua para la planta electrica HB_ 2010"
    alt_label:
      - "geonode:reservoirs"
      - "geodatosbolivia_presidencia_geobolivia_geonode_reservoirs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reservoirs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2174
      sha256: "d21b13a39aad1358339bee60319a27d58879c1ab16590363374c36326a1d0f6e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reservoirs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1497
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reservoirs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17362
      sha256: "fec2c74c46ad2810560c6c7c9956c8c82fb9b5ebb7cdccb3d9e404e90a2365b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoirs/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoirs/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoirs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.909431, -16.456273, -67.770641, -16.412541]
---

# Reservas de agua para la planta electrica HB_ 2010

Este mapa representa las reservas de agua destinadas al funcionamiento de las plantas HB (Hidroeléctrica Boliviana S. A.) en temporada de estiaje, fortaleciendo la oferta de energía eléctrica en el Sistema Interconectado Nacional (SIN). Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:reservoirs`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_reservoirs`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reservoirs)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-67.909431, -16.456273, -67.770641, -16.412541]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoirs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reservoirs) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reservoirs`).
[^metadata]: Metadatos de geonode:reservoirs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoirs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reservoirs/datapackage.json`).
