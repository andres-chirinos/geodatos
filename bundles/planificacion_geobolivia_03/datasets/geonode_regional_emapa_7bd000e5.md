---
type: "Dataset"
title: "Localización de Oficinas Regionales EMAPA (2017)"
description: "Información geoespacial de las oficinas regionales de la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional, actualizado a marzo del 2017. Una politica de EMAPA es la producción de alimentos estratégicos para impulsar la seguridad y soberanía alimentaria."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_regional_emapa_7bd000e5/metadata.json"
    title: "Metadatos de geonode:regional_emapa_7bd000e5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_regional_emapa_7bd000e5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Oficinas Regionales EMAPA (2017)"
    alt_label:
      - "geonode:regional_emapa_7bd000e5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3451
      sha256: "ea587c7a3716993307a6b111a288974a147021cdf05a4a180d0fddddf356dfa8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2593
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18191
      sha256: "013445e73fdcc914a20e77be0f5a307cdf270c3ad97a30451911c69ca63d2df5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_regional_emapa_7bd000e5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_regional_emapa_7bd000e5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_regional_emapa_7bd000e5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.090559, -21.535128, -63.188258, -14.834768]
---

# Localización de Oficinas Regionales EMAPA (2017)

Información geoespacial de las oficinas regionales de la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional, actualizado a marzo del 2017. Una politica de EMAPA es la producción de alimentos estratégicos para impulsar la seguridad y soberanía alimentaria.

## Ficha técnica

- **Capa original:** `geonode:regional_emapa_7bd000e5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.090559, -21.535128, -63.188258, -14.834768]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_regional_emapa_7bd000e5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_regional_emapa_7bd000e5`).
[^metadata]: Metadatos de geonode:regional_emapa_7bd000e5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_regional_emapa_7bd000e5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_regional_emapa_7bd000e5/datapackage.json`).
