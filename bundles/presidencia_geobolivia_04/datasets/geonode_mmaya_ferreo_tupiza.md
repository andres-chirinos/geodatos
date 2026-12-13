---
type: "Dataset"
title: "Vías Férreas - GAM Tupiza"
description: "Información Geográfica de las vías férreas que se encuentra en el Área Protegida Municipal (APM) \"Eco Parque Encantado - Monumento Natural\" en el municipio de Tupiza del departamento de Potosí"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ferreo_tupiza/metadata.json"
    title: "Metadatos de geonode:mmaya_ferreo_tupiza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ferreo_tupiza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vías Férreas - GAM Tupiza"
    alt_label:
      - "geonode:mmaya_ferreo_tupiza"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9274
      sha256: "c973c7b586acb9e5226124b8d7b454eebdc6c3196bf6facebb646d54db8c3bc6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13493
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18418
      sha256: "993c2a16f70feba7164a5b8a18c55d5a6c441843cb223159b45943ea045ca582"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ferreo_tupiza/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ferreo_tupiza/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ferreo_tupiza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.737802, -21.489801, -65.712275, -21.399183]
---

# Vías Férreas - GAM Tupiza

Información Geográfica de las vías férreas que se encuentra en el Área Protegida Municipal (APM) "Eco Parque Encantado - Monumento Natural" en el municipio de Tupiza del departamento de Potosí

## Ficha técnica

- **Capa original:** `geonode:mmaya_ferreo_tupiza`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.737802, -21.489801, -65.712275, -21.399183]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ferreo_tupiza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ferreo_tupiza`).
[^metadata]: Metadatos de geonode:mmaya_ferreo_tupiza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ferreo_tupiza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ferreo_tupiza/datapackage.json`).
