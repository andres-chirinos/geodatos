---
type: "Dataset"
title: "Focos ap 0206 2608"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2608_b3ae5c40/metadata.json"
    title: "Metadatos de geonode:focos_ap_0206_2608_b3ae5c40 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2608_b3ae5c40/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos ap 0206 2608"
    alt_label:
      - "geonode:focos_ap_0206_2608_b3ae5c40"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30815
      sha256: "620a84ec1418b6dcb27fc7da8d4966aed9782440388c16c53d330134a4b6d2ab"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 190313
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45549
      sha256: "88be645d0c20411c0803074e72a6d131376ab904c53244ca652b7058eb2338ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2608_b3ae5c40/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2608_b3ae5c40/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2608_b3ae5c40/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.06444, -21.98357, -58.27065, -9.84922]
---

# Focos ap 0206 2608

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:focos_ap_0206_2608_b3ae5c40`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 423
- **Extensión WGS84:** `[-69.06444, -21.98357, -58.27065, -9.84922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2608_b3ae5c40/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_2608_b3ae5c40`).
[^metadata]: Metadatos de geonode:focos_ap_0206_2608_b3ae5c40 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2608_b3ae5c40/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_2608_b3ae5c40/datapackage.json`).
