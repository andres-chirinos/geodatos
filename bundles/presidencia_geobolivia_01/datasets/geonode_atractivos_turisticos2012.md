---
type: "Dataset"
title: "Mapa de atractivos turísticos de Bolivia_ 2012"
description: "Este mapa presenta la distribución espacial de los atractivos turísticos: elementos naturales, culturales o productos antropológicos, de gran incidencia en el proceso de decisión del turista. El conjunto de atractivos, incluye a su vez una descripción del destino, localización y una serie de recome…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_turisticos2012/metadata.json"
    title: "Metadatos de geonode:atractivos_turisticos2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_turisticos2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de atractivos turísticos de Bolivia_ 2012"
    alt_label:
      - "geonode:atractivos_turisticos2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20866
      sha256: "0691105ae2415f04aa98ccd10f9bfda18b40f011a64a065a793ec71f861eb393"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 76461
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26942
      sha256: "15cc826633399d08f4f3f21a9241771c1f127a7ff9798965370a5816d5713ea9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_turisticos2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_turisticos2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_turisticos2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.173069, -22.828244, -63.181475, -11.017931]
---

# Mapa de atractivos turísticos de Bolivia_ 2012

Este mapa presenta la distribución espacial de los atractivos turísticos: elementos naturales, culturales o productos antropológicos, de gran incidencia en el proceso de decisión del turista. El conjunto de atractivos, incluye a su vez una descripción del destino, localización y una serie de recomendaciones que permitan disfrutar al máximo de los atractivos incluidos en el programa de gestión territorial turístico “Destino Bolivia” que viene incentivando el Viceministerio de Turismo en el 2012.

## Ficha técnica

- **Capa original:** `geonode:atractivos_turisticos2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 173
- **Extensión WGS84:** `[-69.173069, -22.828244, -63.181475, -11.017931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_turisticos2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atractivos_turisticos2012`).
[^metadata]: Metadatos de geonode:atractivos_turisticos2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_turisticos2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atractivos_turisticos2012/datapackage.json`).
