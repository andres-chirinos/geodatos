---
type: "Dataset"
title: "Lugares Turísticos de Bolivia_ 2019"
description: "El mapa muestra la localización de 28 lugares turísticos que se hallan en el Estado Plurinacional de Bolivia, distribuidos en 8 departamentos estos sitios son: Tupiza, Coroico, Rurrenabaque, Tarabuco, Copacabana, Isla del Sol, Villazón, Chochis, Roboré, Samaipata, Cotagaita, Bermejo, Padcaya, Tarij…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lugar_turistico_2019/metadata.json"
    title: "Metadatos de geonode:lugar_turistico_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lugar_turistico_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lugares Turísticos de Bolivia_ 2019"
    alt_label:
      - "geonode:lugar_turistico_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4473
      sha256: "7b70d6e23f3e9c2b4ab686861b8f1aef510f3f86887c4a39a0b062380e68bfcd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8283
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20018
      sha256: "e01ca7fe54cbbf46e99d2d4891970e9a16128396db272f85afa8132808660014"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lugar_turistico_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lugar_turistico_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lugar_turistico_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.178898, -22.729511, -59.595265, -14.233086]
---

# Lugares Turísticos de Bolivia_ 2019

El mapa muestra la localización de 28 lugares turísticos que se hallan en el Estado Plurinacional de Bolivia, distribuidos en 8 departamentos estos sitios son: Tupiza, Coroico, Rurrenabaque, Tarabuco, Copacabana, Isla del Sol, Villazón, Chochis, Roboré, Samaipata, Cotagaita, Bermejo, Padcaya, Tarija, Santiago de Chiquitos, Tiawanacu, La Paz, Sucre, Cochabamba, Vallegrande, Potosí, Uyuni, Yacuiba, Madidi, Oruro, Espejillos, Santa Cruz. Bolivia es un país con mucho potencial turístico, que cuenta con variados atractivos turísticos, debido a su diversa cultura, regiones geográficas, rica historia y gastronomía. Información actualizada a enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:lugar_turistico_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-69.178898, -22.729511, -59.595265, -14.233086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lugar_turistico_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lugar_turistico_2019`).
[^metadata]: Metadatos de geonode:lugar_turistico_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lugar_turistico_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lugar_turistico_2019/datapackage.json`).
