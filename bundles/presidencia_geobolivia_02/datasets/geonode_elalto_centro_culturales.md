---
type: "Dataset"
title: "Mapa Centros Culturales del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación y características de los Centros Culturales del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000. Obtenida a través de relevamiento de campo.. Información proporcionada del Atlas Geográfico del Municipio…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_centro_culturales/metadata.json"
    title: "Metadatos de geonode:elalto_centro_culturales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_centro_culturales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Centros Culturales del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_centro_culturales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11260
      sha256: "a907b1b94309d2659e55c5d53cb3a76585ded2d1ef058c67119a81f439a31d78"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23245
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24545
      sha256: "97d6e411d7c76d842ce16554eb66180864dcbd6a32cc1fee9870f5ef7a4784d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_centro_culturales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_centro_culturales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_centro_culturales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250709, -16.566293, -68.149941, -16.46642]
---

# Mapa Centros Culturales del Municipio El Alto 2015

La información geográfica muestra la ubicación y características de los Centros Culturales del Municipio de El Alto, con sistema de referencia  WGS84, proyección UTM Zona 19Sur a escala 1:1000. Obtenida a través de relevamiento de campo.. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_centro_culturales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35
- **Extensión WGS84:** `[-68.250709, -16.566293, -68.149941, -16.46642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_centro_culturales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_centro_culturales`).
[^metadata]: Metadatos de geonode:elalto_centro_culturales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_centro_culturales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_centro_culturales/datapackage.json`).
