---
type: "Dataset"
title: "Mapa de Cobertura de Gas Natural del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación y características de la Cobertura de Gas Natural del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Muni…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_gasnatural/metadata.json"
    title: "Metadatos de geonode:elalto_cobertura_gasnatural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_gasnatural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Cobertura de Gas Natural del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_cobertura_gasnatural"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28798
      sha256: "333b6c5daebec6296e5ab89208d22c86276e1db2bf84f24d4af9bdedd17d4299"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63390
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52603
      sha256: "beb18a4564f2f0ee3b3c4d6923f5160d4ccefcc72defbeea72564c905f36d093"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_gasnatural/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_gasnatural/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_gasnatural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.285248, -16.634555, -68.144908, -16.44843]
---

# Mapa de Cobertura de Gas Natural del Municipio El Alto 2015

La información geográfica muestra la ubicación y características de la Cobertura de Gas Natural del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_cobertura_gasnatural`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.285248, -16.634555, -68.144908, -16.44843]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_gasnatural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_gasnatural`).
[^metadata]: Metadatos de geonode:elalto_cobertura_gasnatural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_gasnatural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_gasnatural/datapackage.json`).
