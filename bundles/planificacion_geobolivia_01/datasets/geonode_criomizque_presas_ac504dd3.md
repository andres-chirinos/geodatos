---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Presas, Bolivia"
description: "Información geográfica de la georreferenciación e información relevante de las 7 Presas existentes en la Cuenca del Río Mizque que es para uso de riego. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_presas_ac504dd3/metadata.json"
    title: "Metadatos de geonode:criomizque_presas_ac504dd3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_presas_ac504dd3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Presas, Bolivia"
    alt_label:
      - "geonode:criomizque_presas_ac504dd3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4941
      sha256: "027a8d009c74dc23f91a1fbe4b135de8bc6c79b00325fc63ace3854bc7ed48aa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3849
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20253
      sha256: "b97ba423d7158dff931b8db21320e691ed285852b26a2e5e03ab1cd6b6e27130"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_presas_ac504dd3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_presas_ac504dd3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_presas_ac504dd3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.6514, -18.2486, -64.5731, -17.5814]
---

# Plan Director Cuenca Río Mizque - Presas, Bolivia

Información geográfica de la georreferenciación e información relevante de las 7 Presas existentes en la Cuenca del Río Mizque que es para uso de riego. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_presas_ac504dd3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-65.6514, -18.2486, -64.5731, -17.5814]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_presas_ac504dd3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_presas_ac504dd3`).
[^metadata]: Metadatos de geonode:criomizque_presas_ac504dd3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_presas_ac504dd3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_presas_ac504dd3/datapackage.json`).
