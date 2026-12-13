---
type: "Dataset"
title: "Mapa de predominancia de idiomas por municipio en Bolivia_ 2002"
description: "Este mapa muestra el idioma predominante tales como el uso del castellano, quechua, aymara y guaraní, además de los idiomas extranjeros en Bolivia, las combinaciones de uso de idiomas están referidas a 5 posibles alternativas a nivel municipal que fueron diferenciados en el mapa por tonalidades de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_idiomapredominante/metadata.json"
    title: "Metadatos de geonode:idiomapredominante en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_idiomapredominante/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de predominancia de idiomas por municipio en Bolivia_ 2002"
    alt_label:
      - "geonode:idiomapredominante"
      - "geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1012127
      sha256: "3b2fafc2f87f3a5ae11068dbc356ad9058ce661a49dcd6a3f29553fc14f83fcb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3106684
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 271303
      sha256: "ae2ba70c2ca87e89e7e34f5363491f094a86d9730c2fc14f41b44ff8db48bf60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_idiomapredominante/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_idiomapredominante/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_idiomapredominante/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.656378, -22.900664, -57.475191, -9.654729]
---

# Mapa de predominancia de idiomas por municipio en Bolivia_ 2002

Este mapa muestra el idioma predominante tales como el uso del castellano, quechua, aymara y guaraní, además de los idiomas extranjeros en Bolivia, las combinaciones de uso de idiomas están referidas a 5 posibles alternativas a nivel municipal que fueron diferenciados en el mapa por tonalidades de color. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:idiomapredominante`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-69.656378, -22.900664, -57.475191, -9.654729]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_idiomapredominante/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_idiomapredominante`).
[^metadata]: Metadatos de geonode:idiomapredominante en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_idiomapredominante/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_idiomapredominante/datapackage.json`).
