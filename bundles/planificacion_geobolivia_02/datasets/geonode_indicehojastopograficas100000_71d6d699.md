---
type: "Dataset"
title: "100000 - IGM (2003)"
description: "Cobertura de hojas topográficas del territorio nacional, elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:100000 en el año 2003."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas100000_71d6d699/metadata.json"
    title: "Metadatos de geonode:indicehojastopograficas100000_71d6d699 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas100000_71d6d699/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "100000 - IGM (2003)"
    alt_label:
      - "geonode:indicehojastopograficas100000_71d6d699"
      - "geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28801
      sha256: "2dadd79158ccf8d0ef42fda7b3b3b6e9ba64fe6ccce1f9b79abcf9559bc0cb5f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 234897
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55949
      sha256: "5dd907144cc415464e244ec6f3aa238aa916423dad4aff6ceda6ccb11007c75d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas100000_71d6d699/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas100000_71d6d699/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas100000_71d6d699/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.99998, -23.000004, -57.000024, -9.50005]
---

# 100000 - IGM (2003)

Cobertura de hojas topográficas del territorio nacional, elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:100000 en el año 2003.

## Ficha técnica

- **Capa original:** `geonode:indicehojastopograficas100000_71d6d699`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 436
- **Extensión WGS84:** `[-69.99998, -23.000004, -57.000024, -9.50005]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas100000_71d6d699/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas100000_71d6d699`).
[^metadata]: Metadatos de geonode:indicehojastopograficas100000_71d6d699 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas100000_71d6d699/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas100000_71d6d699/datapackage.json`).
