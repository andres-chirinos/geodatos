---
type: "Dataset"
title: "Mosaico de cartas geológicas escala 1:250000 - SERGEOTECMIN"
description: "Cobertura de cartas geológicas escala 1:100000 del territorio nacional, elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en base a la distribución de cartas geológicas disponibles en el año 2014 a escala 1:250000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_250000/metadata.json"
    title: "Metadatos de geonode:mosaico_cartageologica_250000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_250000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de cartas geológicas escala 1:250000 - SERGEOTECMIN"
    alt_label:
      - "geonode:mosaico_cartageologica_250000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2083550
      sha256: "68613c815c729d422677ef35cd6b7fa83192c6eea6f90eddb151b2485511ee9e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5065165
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 226863
      sha256: "b732df4bbf4692d1397ac015ec95ab6e1039200d2de90b402ca03d91547a4454"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_250000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_250000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_250000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Mosaico de cartas geológicas escala 1:250000 - SERGEOTECMIN

Cobertura de cartas geológicas escala 1:100000 del territorio nacional, elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en base a la distribución de cartas geológicas disponibles en el año 2014 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:mosaico_cartageologica_250000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 132
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_250000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_250000`).
[^metadata]: Metadatos de geonode:mosaico_cartageologica_250000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_250000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_250000/datapackage.json`).
