---
type: "Dataset"
title: "Oficinas Regionales del INSA"
description: "Información geográfica de la ubicación de las oficinas regionales del Instituto de Seguro Agrario (INSA)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_regionales_67e0579f/metadata.json"
    title: "Metadatos de geonode:oficinas_regionales_67e0579f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_regionales_67e0579f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Oficinas Regionales del INSA"
    alt_label:
      - "geonode:oficinas_regionales_67e0579f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3248
      sha256: "1a1527c7123a17ff20da4cd434e277657b90c631c5ec04e8d5d7166aec61a6c3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2189
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19864
      sha256: "e2806309523bbf39a40dadc96c004bad9328a68b8654e4c0f2122f1471e9826f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_regionales_67e0579f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_regionales_67e0579f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_regionales_67e0579f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.136394, -19.581658, -63.213345, -16.497275]
---

# Oficinas Regionales del INSA

Información geográfica de la ubicación de las oficinas regionales del Instituto de Seguro Agrario (INSA)

## Ficha técnica

- **Capa original:** `geonode:oficinas_regionales_67e0579f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.136394, -19.581658, -63.213345, -16.497275]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_regionales_67e0579f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_regionales_67e0579f`).
[^metadata]: Metadatos de geonode:oficinas_regionales_67e0579f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_regionales_67e0579f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_regionales_67e0579f/datapackage.json`).
