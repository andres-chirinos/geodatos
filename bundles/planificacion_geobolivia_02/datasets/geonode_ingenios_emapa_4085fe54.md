---
type: "Dataset"
title: "Localización de Ingenios EMAPA (2017)"
description: "Información geoespacial que muestra los ingenios con los que coordina y trabaja la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional. Elaborado por EMAPA y actualizado a marzo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingenios_emapa_4085fe54/metadata.json"
    title: "Metadatos de geonode:ingenios_emapa_4085fe54 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingenios_emapa_4085fe54/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Ingenios EMAPA (2017)"
    alt_label:
      - "geonode:ingenios_emapa_4085fe54"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4328
      sha256: "9499e5165401eabfaf5fa702e9988e9944c61ae687f19c9620bc59053622b22d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6495
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18749
      sha256: "df68a1aa86667cb1c1186ae97664a2b080d3cbc19d0b0ce0c09a1152406c7cad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingenios_emapa_4085fe54/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingenios_emapa_4085fe54/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingenios_emapa_4085fe54/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.872039, -17.405214, -63.247005, -14.824447]
---

# Localización de Ingenios EMAPA (2017)

Información geoespacial que muestra los ingenios con los que coordina y trabaja la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional. Elaborado por EMAPA y actualizado a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:ingenios_emapa_4085fe54`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-64.872039, -17.405214, -63.247005, -14.824447]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingenios_emapa_4085fe54/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ingenios_emapa_4085fe54`).
[^metadata]: Metadatos de geonode:ingenios_emapa_4085fe54 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingenios_emapa_4085fe54/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingenios_emapa_4085fe54/datapackage.json`).
