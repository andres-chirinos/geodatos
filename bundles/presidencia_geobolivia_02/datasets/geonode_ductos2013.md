---
type: "Dataset"
title: "Red de transporte de hidrocarburos por ductos, YPFB Transporte - 2013"
description: "La presente información muestra la red de ductos de aproximadamente 6,000 kilómetros destinados al transporte de gas natural e hidrocarburos líquidos (petróleo crudo, GLP Gas Licuado de Petroleo, excedentes de refinación y condensado) administrados por Yacimientos Petrolíferos Fiscales Bolivianos .…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ductos2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ductos2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos2013/metadata.json"
    title: "Metadatos de geonode:ductos2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de transporte de hidrocarburos por ductos, YPFB Transporte - 2013"
    alt_label:
      - "geonode:ductos2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ductos2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ductos2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2745244
      sha256: "d2163a46fd3756e45f33b6bd5b70be3752c87f6e74477c879beb34ff69eded91"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ductos2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5648414
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ductos2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 184598
      sha256: "d949642d4fa58fce637ca6b5d3254fbde48bd3926bb97f8bcd590b4a7adfa122"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.322681, -22.041371, -62.902099, -16.579459]
---

# Red de transporte de hidrocarburos por ductos, YPFB Transporte - 2013

La presente información muestra la red de ductos de aproximadamente 6,000 kilómetros destinados al transporte de gas natural e hidrocarburos líquidos (petróleo crudo, GLP Gas Licuado de Petroleo, excedentes de refinación y condensado) administrados por Yacimientos Petrolíferos Fiscales Bolivianos . Elaborado con datos actualizados a marzo de 2013 por YPFB Transporte S.A., empresa nacional que trabaja con tecnología de punta, normas y certificaciones internacionales que actualmente es propietaria y opera más de 3,000 km. de gasoductos y 2,700 km. de oleoductos aproximadamente.

## Ficha técnica

- **Capa original:** `geonode:ductos2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ductos2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ductos2013)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 100
- **Extensión WGS84:** `[-70.322681, -22.041371, -62.902099, -16.579459]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ductos2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ductos2013`).
[^metadata]: Metadatos de geonode:ductos2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos2013/datapackage.json`).
