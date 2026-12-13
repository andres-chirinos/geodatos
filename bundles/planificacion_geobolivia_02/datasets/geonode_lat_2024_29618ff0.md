---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia (2023)"
description: "AUTORIDAD DE FISCALIZACIÓN Y CONTROL SOCIAL DE ELECTRICIDAD ADMINISTRACIÓN Y PROCESAMIENTO: UNIDAD DE COORDINACIÓN REGULACIÓN Y TÉCNICA Gx, Tx y Dx: EMPRESAS Y COOPERATIVAS DEL SECTOR ELÉCTRICO LÍNEA DE ALTA TENSIÓN SISTEMA INTERCONECTADO NACIONAL Y DEL SISTEMA TRONCAL DE INTERCONEXIÓN, GEOGRÁFICA,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lat_2024_29618ff0/metadata.json"
    title: "Metadatos de geonode:lat_2024_29618ff0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lat_2024_29618ff0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de alta tensión en Bolivia (2023)"
    alt_label:
      - "geonode:lat_2024_29618ff0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 377314
      sha256: "2b700db672e8d1957c1c5c53f05c4664e6a7ffede1e3c4a24058cfce04371604"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 804845
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 109341
      sha256: "c988e4ced3761bc63db093cd38c79d6629f167e3984a19983358850bca67c686"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lat_2024_29618ff0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lat_2024_29618ff0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lat_2024_29618ff0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.039341, -22.711659, -62.513597, -14.340621]
---

# Red eléctrica de alta tensión en Bolivia (2023)

AUTORIDAD DE FISCALIZACIÓN Y CONTROL SOCIAL DE ELECTRICIDAD ADMINISTRACIÓN Y PROCESAMIENTO: UNIDAD DE COORDINACIÓN REGULACIÓN Y TÉCNICA Gx, Tx y Dx: EMPRESAS Y COOPERATIVAS DEL SECTOR ELÉCTRICO LÍNEA DE ALTA TENSIÓN SISTEMA INTERCONECTADO NACIONAL Y DEL SISTEMA TRONCAL DE INTERCONEXIÓN, GEOGRÁFICA, BOLIVIA INFORMACIÓN ORIGINAL MANEJADA EN BASES DE DATOS GEOGRÁFICAS DE ESRI, EN ADMINISTRADOR DE BASE DE DATOS POSTGRESQL

## Ficha técnica

- **Capa original:** `geonode:lat_2024_29618ff0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 296
- **Extensión WGS84:** `[-69.039341, -22.711659, -62.513597, -14.340621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lat_2024_29618ff0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lat_2024_29618ff0`).
[^metadata]: Metadatos de geonode:lat_2024_29618ff0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lat_2024_29618ff0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lat_2024_29618ff0/datapackage.json`).
