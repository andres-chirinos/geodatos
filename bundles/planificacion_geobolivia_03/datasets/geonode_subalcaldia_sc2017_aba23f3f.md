---
type: "Dataset"
title: "Localización de sub alcaldías del municipio de Santa Cruz de la Sierra (2017)"
description: "Localización de las quince (15) sub alcaldías del Municipio de Santa Cruz de la Sierra, con sus direcciones y teléfonos, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldia_sc2017_aba23f3f/metadata.json"
    title: "Metadatos de geonode:subalcaldia_sc2017_aba23f3f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldia_sc2017_aba23f3f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de sub alcaldías del municipio de Santa Cruz de la Sierra (2017)"
    alt_label:
      - "geonode:subalcaldia_sc2017_aba23f3f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2461
      sha256: "49a1cf4af29925ca1b3920e1ccaf7c130a636fd35e36975708d00cfdc3cd190c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3432
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18059
      sha256: "471cea5c56d294f7c5e161dfa1a90e7789ed75f07a99859aac37475772a2cecc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldia_sc2017_aba23f3f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldia_sc2017_aba23f3f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldia_sc2017_aba23f3f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.224865, -17.882308, -62.826743, -17.644411]
---

# Localización de sub alcaldías del municipio de Santa Cruz de la Sierra (2017)

Localización de las quince (15) sub alcaldías del Municipio de Santa Cruz de la Sierra, con sus direcciones y teléfonos, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017.

## Ficha técnica

- **Capa original:** `geonode:subalcaldia_sc2017_aba23f3f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-63.224865, -17.882308, -62.826743, -17.644411]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldia_sc2017_aba23f3f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldia_sc2017_aba23f3f`).
[^metadata]: Metadatos de geonode:subalcaldia_sc2017_aba23f3f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldia_sc2017_aba23f3f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldia_sc2017_aba23f3f/datapackage.json`).
