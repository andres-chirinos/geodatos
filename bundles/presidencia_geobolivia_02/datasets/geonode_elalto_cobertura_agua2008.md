---
type: "Dataset"
title: "Mapa Cobertura de Red de Agua Potable 2008 del Municipio El Alto 2015"
description: "La Información geográfica muestra la ubicación y características de las coberturas de red de Agua Potable gestión 2008 del Municipio de El Alto. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_agua2008/metadata.json"
    title: "Metadatos de geonode:elalto_cobertura_agua2008 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_agua2008/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Cobertura de Red de Agua Potable 2008 del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_cobertura_agua2008"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24085
      sha256: "15ba5cb7ee543c469eb1d4c47888ce04456e04dd94f8ccb8259752f57aba3566"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46021
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41024
      sha256: "f3b59243482b807f3323c24174f977a399ee8fb3753d7e93bb7f257b89acb714"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_agua2008/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_agua2008/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_agua2008/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.288314, -16.631863, -68.145109, -16.451684]
---

# Mapa Cobertura de Red de Agua Potable 2008 del Municipio El Alto 2015

La Información geográfica muestra la ubicación y características de las coberturas de red de Agua Potable gestión 2008 del Municipio de El Alto.  Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_cobertura_agua2008`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-68.288314, -16.631863, -68.145109, -16.451684]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_agua2008/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_cobertura_agua2008`).
[^metadata]: Metadatos de geonode:elalto_cobertura_agua2008 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_agua2008/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_cobertura_agua2008/datapackage.json`).
