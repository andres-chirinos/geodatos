---
type: "Dataset"
title: "Localización Contenedores de Basura Ciudad de La Paz, Bolivia 2020"
description: "El mapa muestra la localización de los contenedores de basura ubicadas en la ciudad de Nuestra Señora de La Paz, distribuidos en los macrodistritos al servicio de la población paceña. Información obtenida del Gobierno Autónomo Municipal de La Paz a noviembre 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_basura_contenedor_lpz/metadata.json"
    title: "Metadatos de geonode:basura_contenedor_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_basura_contenedor_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Contenedores de Basura Ciudad de La Paz, Bolivia 2020"
    alt_label:
      - "geonode:basura_contenedor_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58210
      sha256: "029e4ce87fe09717122bf521b5f4a4f03889e1bb4df49dd1bd761116b853c815"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 334767
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39598
      sha256: "b8cf66e331260159bb929bc05cf5ad5bd6827498435fb348d2be3c1dc67de185"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_basura_contenedor_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_basura_contenedor_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_basura_contenedor_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.1647, -16.594578, -68.043248, -16.454516]
---

# Localización Contenedores de Basura Ciudad de La Paz, Bolivia 2020

El mapa muestra la localización de los contenedores de basura ubicadas en la ciudad de Nuestra Señora de La Paz, distribuidos en los macrodistritos al servicio de la población paceña. Información obtenida del Gobierno Autónomo Municipal de La Paz a noviembre 2020.

## Ficha técnica

- **Capa original:** `geonode:basura_contenedor_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1224
- **Extensión WGS84:** `[-68.1647, -16.594578, -68.043248, -16.454516]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_basura_contenedor_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_basura_contenedor_lpz`).
[^metadata]: Metadatos de geonode:basura_contenedor_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_basura_contenedor_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_basura_contenedor_lpz/datapackage.json`).
