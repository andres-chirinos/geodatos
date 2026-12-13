---
type: "Dataset"
title: "Mapa de oficinas del Servicio General de Identificación Personal (SEGIP)_ 2017"
description: "Desde el 27 de junio de 2011, se promulgo la ley N°145 que crea el Servicio General de Identificación Personal - SEGIP, y el Servicio General de Licencias para Conducir - SEGELIC, institución responsable del manejo, administración y registro de los datos de identificación de los bolivianos y bolivi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segip_oficinas_2017/metadata.json"
    title: "Metadatos de geonode:segip_oficinas_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segip_oficinas_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de oficinas del Servicio General de Identificación Personal (SEGIP)_ 2017"
    alt_label:
      - "geonode:segip_oficinas_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11080
      sha256: "b49a198bc22ec7fc9ee43981b26683dff3f78b7dc4a0b03e4a701046246495bc"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32523
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25487
      sha256: "e16b2d3be37a858d29fa8d7af1ed492146c86937b3a4614be046bde4a206e629"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segip_oficinas_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segip_oficinas_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segip_oficinas_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.758946, -22.730923, -57.795961, -10.815983]
---

# Mapa de oficinas del Servicio General de Identificación Personal (SEGIP)_ 2017

Desde el 27 de junio de 2011, se promulgo la ley N°145 que crea el Servicio General de Identificación Personal - SEGIP, y el Servicio General de Licencias para Conducir - SEGELIC, institución responsable del manejo, administración y registro de los datos de identificación de los bolivianos y bolivianas facultada para otorgar la cedula de Identidad y sanear los datos de identificación, y el Servicio General de Licencias para Conducir.

## Ficha técnica

- **Capa original:** `geonode:segip_oficinas_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 59
- **Extensión WGS84:** `[-68.758946, -22.730923, -57.795961, -10.815983]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segip_oficinas_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_segip_oficinas_2017`).
[^metadata]: Metadatos de geonode:segip_oficinas_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segip_oficinas_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segip_oficinas_2017/datapackage.json`).
