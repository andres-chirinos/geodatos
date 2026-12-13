---
type: "Dataset"
title: "Mapa Radiación Solar Media de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
description: "La radiación solar es la generatriz de todos los procesos meteorológicos y climáticos que se dan en la superficie terrestre, igualmente el sol es imprescindible para la vida de animales y plantas, en el mapa se observa que el sector Noreste de la Región Metropolitana del Departamento de La Paz pres…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_radiacionsolarmedia_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Radiación Solar Media de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017"
    alt_label:
      - "geonode:metropoli_radiacionsolarmedia_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 77227
      sha256: "37e213eb39512ad8a4696c08fae5f6c817008096059a4d1c044dd1f567c13bb4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 143686
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43500
      sha256: "4cd6baedbee98ce4cdaa2526ad94be8c39be1e02e7109d391bae21f0f61de798"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Mapa Radiación Solar Media de la Región Metropolitana del Departamento de La Paz_ Bolivia 2017

La radiación solar es la generatriz de todos los procesos meteorológicos y climáticos que se dan en la superficie terrestre, igualmente el sol es imprescindible para la vida de animales y plantas, en el mapa se observa que el sector Noreste de la Región Metropolitana del Departamento de La Paz presenta los valores más bajos de radiación, entre los 4.5 hasta 5.4 Kwh/m2-dia debido a que el territorio está ubicado en una zona de baja altitud sobre el nivel del mar. En el sector Suroeste la radiación solar aumenta al encontrarse el altiplano con un clima seco y una altitud mayor con respecto al nivel del mar, presenta valores de 5.4 hasta 6.3 Kwh/m2-dia. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_radiacionsolarmedia_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_radiacionsolarmedia_lpz`).
[^metadata]: Metadatos de geonode:metropoli_radiacionsolarmedia_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_radiacionsolarmedia_lpz/datapackage.json`).
