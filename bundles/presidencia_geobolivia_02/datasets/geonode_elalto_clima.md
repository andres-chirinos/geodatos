---
type: "Dataset"
title: "Mapa Clasificación Climática del Municipio El Alto 2015"
description: "La información geográfica muestra la clasificación de climática del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM 19 Sur, a escala 1: 15000, obtenida del Servicio Nacional de Meteorología e Hidrología año 2012. Fuente Altas Geográfico del Municipio de El Alto presentado el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_clima/metadata.json"
    title: "Metadatos de geonode:elalto_clima en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_clima/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Clasificación Climática del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_clima"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16567
      sha256: "0d5f2986c03232424a85713119b656b7a578e9ad712c711e055f6ce6e5a5eb32"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31217
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32464
      sha256: "fdd373567468d03a37e73eaae57df5c542e98420219691f584885302014963ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_clima/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_clima/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_clima/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.32013, -16.666984, -68.129708, -16.263057]
---

# Mapa Clasificación Climática del Municipio El Alto 2015

La información geográfica muestra la clasificación de climática del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM 19 Sur, a escala 1: 15000, obtenida del Servicio Nacional de Meteorología e Hidrología año 2012. Fuente Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_clima`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.32013, -16.666984, -68.129708, -16.263057]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_clima/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_clima`).
[^metadata]: Metadatos de geonode:elalto_clima en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_clima/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_clima/datapackage.json`).
