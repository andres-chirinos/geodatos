---
type: "Dataset"
title: "Mapa Urbanizaciones del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación y características de las Urbanizaciones del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000. Obtenida a través de DATC-GAMEA y actualizada por DOTPE-GAMEA. Información proporcionada del Atlas Geográfico…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbanizaciones/metadata.json"
    title: "Metadatos de geonode:elalto_urbanizaciones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbanizaciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Urbanizaciones del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_urbanizaciones"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 109925
      sha256: "4961a510707235f8ad39bb4e36f51e1dc5c11edafb2c108e5ec4ecee86d5b892"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 486799
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129998
      sha256: "27bbb7cdb6babb1ec69f87e2c820f77259ac354d27ba699a8127ef6d8771bf6d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbanizaciones/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbanizaciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbanizaciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.290806, -16.634065, -68.1453, -16.449257]
---

# Mapa Urbanizaciones del Municipio El Alto 2015

La información geográfica muestra la ubicación y características de las Urbanizaciones del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000. Obtenida a través de DATC-GAMEA y actualizada por DOTPE-GAMEA.  Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_urbanizaciones`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 698
- **Extensión WGS84:** `[-68.290806, -16.634065, -68.1453, -16.449257]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbanizaciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_urbanizaciones`).
[^metadata]: Metadatos de geonode:elalto_urbanizaciones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbanizaciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_urbanizaciones/datapackage.json`).
