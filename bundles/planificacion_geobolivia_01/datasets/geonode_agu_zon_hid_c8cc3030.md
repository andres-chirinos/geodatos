---
type: "Dataset"
title: "Zonas Hidrológicas - Sistema TDPS"
description: "El Plan Director Global Binacional define catorce zonas hidrológicas para la planificación de los recursos hídricos."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_zon_hid_c8cc3030/metadata.json"
    title: "Metadatos de geonode:agu_zon_hid_c8cc3030 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_zon_hid_c8cc3030/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Hidrológicas - Sistema TDPS"
    alt_label:
      - "geonode:agu_zon_hid_c8cc3030"
      - "geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9208883
      sha256: "51c2a90c429f572b5d2c80f19b1369544ce0b608de4019978ade218dce0c928e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23306493
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 779356
      sha256: "44dac756d778d1e3536a4791015fe20008624201b530bda8543e774e1a7a0691"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_zon_hid_c8cc3030/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_zon_hid_c8cc3030/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_zon_hid_c8cc3030/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.118759, -20.231673, -66.344683, -14.057225]
---

# Zonas Hidrológicas - Sistema TDPS

El Plan Director Global Binacional define catorce zonas hidrológicas para la planificación de los recursos hídricos.

## Ficha técnica

- **Capa original:** `geonode:agu_zon_hid_c8cc3030`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-71.118759, -20.231673, -66.344683, -14.057225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_zon_hid_c8cc3030/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agu_zon_hid_c8cc3030`).
[^metadata]: Metadatos de geonode:agu_zon_hid_c8cc3030 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_zon_hid_c8cc3030/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agu_zon_hid_c8cc3030/datapackage.json`).
