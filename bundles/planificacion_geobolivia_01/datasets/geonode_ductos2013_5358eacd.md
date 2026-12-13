---
type: "Dataset"
title: "Red de transporte de hidrocarburos por ductos, YPFB Transporte (2013)"
description: "Información geoespacial de la red de ductos de aproximadamente 6,000 kilómetros destinados al transporte de gas natural e hidrocarburos líquidos (petróleo crudo, GLP Gas Licuado de Petroleo, excedentes de refinación y condensado) administrados por Yacimientos Petrolíferos Fiscales Bolivianos . Elab…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos2013_5358eacd/metadata.json"
    title: "Metadatos de geonode:ductos2013_5358eacd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos2013_5358eacd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de transporte de hidrocarburos por ductos, YPFB Transporte (2013)"
    alt_label:
      - "geonode:ductos2013_5358eacd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2526002
      sha256: "6146a60feed9a01597208b937125c5acea032147236fc3b64de2b735b3c6ac62"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5649806
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 184598
      sha256: "d949642d4fa58fce637ca6b5d3254fbde48bd3926bb97f8bcd590b4a7adfa122"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos2013_5358eacd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos2013_5358eacd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos2013_5358eacd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.322681, -22.041371, -62.902099, -16.579459]
---

# Red de transporte de hidrocarburos por ductos, YPFB Transporte (2013)

Información geoespacial de la red de ductos de aproximadamente 6,000 kilómetros destinados al transporte de gas natural e hidrocarburos líquidos (petróleo crudo, GLP Gas Licuado de Petroleo, excedentes de refinación y condensado) administrados por Yacimientos Petrolíferos Fiscales Bolivianos . Elaborado con datos actualizados a marzo de 2013 por YPFB Transporte S.A., empresa nacional que trabaja con tecnología de punta, normas y certificaciones internacionales que actualmente es propietaria y opera más de 3,000 km. de gasoductos y 2,700 km. de oleoductos aproximadamente.

## Ficha técnica

- **Capa original:** `geonode:ductos2013_5358eacd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 100
- **Extensión WGS84:** `[-70.322681, -22.041371, -62.902099, -16.579459]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos2013_5358eacd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ductos2013_5358eacd`).
[^metadata]: Metadatos de geonode:ductos2013_5358eacd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos2013_5358eacd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos2013_5358eacd/datapackage.json`).
