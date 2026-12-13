---
type: "Dataset"
title: "Mapa de pueblos indigenas u originarios por municipio del censo 2001 para Bolivia"
description: "El mapa nos muestra información sobre la distribución de los pueblos indígenas u originarios en los nueve departamentos y que cubre toda la extensión de la superficie Boliviana, con la nueva Constitución Política del Estado Boliviano se reconoce la diversidad cultural y lingüística de los pueblos i…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indigena"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indigena)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indigena/metadata.json"
    title: "Metadatos de geonode:indigena en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indigena/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de pueblos indigenas u originarios por municipio del censo 2001 para Bolivia"
    alt_label:
      - "geonode:indigena"
      - "geodatosbolivia_presidencia_geobolivia_geonode_indigena"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indigena/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9817063
      sha256: "69022bbc58651129970bc4902a043a2659a1732afbde701b6219f56ff54db88d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indigena/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25333610
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indigena/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2069991
      sha256: "eaceae26ceaa15c41f98a9f0f7cc44365634a5ede2ee46bb4b265fe9ad98c3be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indigena/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indigena/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indigena/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643061, -22.902961, -57.453238, -9.666018]
---

# Mapa de pueblos indigenas u originarios por municipio del censo 2001 para Bolivia

El mapa nos muestra información sobre la distribución de los pueblos indígenas u originarios en los nueve departamentos y que cubre toda la extensión de la superficie Boliviana, con la nueva Constitución Política del Estado Boliviano se reconoce la diversidad cultural y lingüística de los pueblos indígenas de Bolivia, en Bolivia coexisten mas de 33 grupos étnicos que se distribuyen de todas las regiones de Bolivia desde las partes altas del altiplano en los que se encuentran los aymaras y quechuas, pasando por los valles que es dominio de los quechuas y llegando al oriente que son tierra de los chiquitanos toda esa diversidad a hecho que tengamos una cultura rica y variada lo que ha llevado a considerar a Bolivia a un país multietnico y pluricultural, dicha información fue recopilada por el Instituto Nacional de Estadística (INE), por el censo del 2001

## Ficha técnica

- **Capa original:** `geonode:indigena`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_indigena`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indigena)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 470
- **Extensión WGS84:** `[-69.643061, -22.902961, -57.453238, -9.666018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indigena/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indigena) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indigena`).
[^metadata]: Metadatos de geonode:indigena en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indigena/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indigena/datapackage.json`).
