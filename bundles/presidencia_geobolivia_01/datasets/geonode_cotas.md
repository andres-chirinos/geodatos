---
type: "Dataset"
title: "Elevaciones (m.s.n.m) del Estado Plurinacional de Bolivia_ 2016"
description: "Este mapa presenta la distribución de las elevaciones o cotas que se hallan en el territorio nacional, son un número que en los mapas indica la altura de un punto sobre el nivel del mar o sobre otro plano de nivel, las unidades son metros sobre el nivel del mar (m.s.n.m). Elaborado en la sección de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cotas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cotas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cotas/metadata.json"
    title: "Metadatos de geonode:cotas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cotas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Elevaciones (m.s.n.m) del Estado Plurinacional de Bolivia_ 2016"
    alt_label:
      - "geonode:cotas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cotas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cotas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32512
      sha256: "8a49773935c66589ae759e13c144407e799c2ea7baa66ee72c0b524c39691e03"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cotas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 140274
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cotas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32961
      sha256: "a958ae7404f46f44998d59a9cf09c80f5af42e71fb4ecdb55d350ade6a0c99d7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cotas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cotas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cotas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.510682, -22.881091, -57.708982, -9.860117]
---

# Elevaciones (m.s.n.m) del Estado Plurinacional de Bolivia_ 2016

Este mapa presenta la distribución de las elevaciones o cotas que se hallan en el territorio nacional, son un número que en los mapas indica la altura de un punto sobre el nivel del mar o sobre otro plano de nivel, las unidades son metros sobre el nivel del mar (m.s.n.m). Elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, datos actualizados hasta 2015.

## Ficha técnica

- **Capa original:** `geonode:cotas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cotas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cotas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 575
- **Extensión WGS84:** `[-69.510682, -22.881091, -57.708982, -9.860117]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cotas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cotas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cotas`).
[^metadata]: Metadatos de geonode:cotas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cotas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cotas/datapackage.json`).
