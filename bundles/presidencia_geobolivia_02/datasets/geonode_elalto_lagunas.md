---
type: "Dataset"
title: "Mapa Lagunas del Municipio El Alto 2015"
description: "La información geográfica muestra los lagos y lagunas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM 19 Sur, a escala 1: 15000, obtenida del Servicio Nacional de Hidrografía Naval año 2012. Información obtenida del Atlas Geográfico del Municipio de El Alto gestión 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_lagunas/metadata.json"
    title: "Metadatos de geonode:elalto_lagunas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_lagunas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Lagunas del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_lagunas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11698
      sha256: "6751f295e2fea0628922fc7269a00beb04ceee5b17fc01a5f1037009c6591bca"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24412
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25140
      sha256: "5010d23e05df803482765240da94584d73b0407b0c703f5ee8e8389c48e174f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_lagunas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_lagunas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_lagunas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.303439, -16.532728, -68.139653, -16.338195]
---

# Mapa Lagunas del Municipio El Alto 2015

La información geográfica muestra los lagos y lagunas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM 19 Sur, a escala 1: 15000, obtenida del Servicio Nacional de Hidrografía Naval año 2012. Información obtenida del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_lagunas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-68.303439, -16.532728, -68.139653, -16.338195]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_lagunas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_lagunas`).
[^metadata]: Metadatos de geonode:elalto_lagunas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_lagunas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_lagunas/datapackage.json`).
