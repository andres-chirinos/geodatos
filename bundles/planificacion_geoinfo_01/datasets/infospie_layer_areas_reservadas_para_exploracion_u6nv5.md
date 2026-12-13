---
type: "Dataset"
title: "Áreas reservadas para exploración"
description: "El mapa presenta las zonas del territorio nacional que han sido designadas y protegidas por el estado para la exploración y explotación de recursos hidrocarburíferos, se observa las aréas reservadas a favor de YPFB y por contrato de Servicio Petrolero (CSP) en el territorio nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_reservadas_para_exploracion_u6nv5/metadata.json"
    title: "Metadatos de infospie:layer_areas_reservadas_para_exploracion_u6nv5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_reservadas_para_exploracion_u6nv5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas reservadas para exploración"
    alt_label:
      - "infospie:layer_areas_reservadas_para_exploracion_u6nv5"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2534283
      sha256: "f66bd5e0322575806c7d98698a27239e5278b72bab898641f8cd38bbc63779fc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10312370
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 371152
      sha256: "c6f42bd955873fdc19cdd544e2b1d2e5ffc50c436f6cfdb88e387427d9914c83"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_reservadas_para_exploracion_u6nv5/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_reservadas_para_exploracion_u6nv5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_reservadas_para_exploracion_u6nv5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.528209, -22.694418, -57.901761, -10.719969]
---

# Áreas reservadas para exploración

El mapa presenta las zonas del territorio nacional que han sido designadas y protegidas por el estado para la exploración y explotación de recursos hidrocarburíferos, se observa las aréas reservadas a favor de YPFB y  por contrato de Servicio Petrolero (CSP) en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_areas_reservadas_para_exploracion_u6nv5`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1075
- **Extensión WGS84:** `[-69.528209, -22.694418, -57.901761, -10.719969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_reservadas_para_exploracion_u6nv5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_reservadas_para_exploracion_u6nv5`).
[^metadata]: Metadatos de infospie:layer_areas_reservadas_para_exploracion_u6nv5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_reservadas_para_exploracion_u6nv5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_reservadas_para_exploracion_u6nv5/datapackage.json`).
