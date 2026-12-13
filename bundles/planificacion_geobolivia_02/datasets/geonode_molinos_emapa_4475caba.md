---
type: "Dataset"
title: "Localización de Molinos EMAPA (2017)"
description: "Localización de los molinos que administra la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional, los molinos es una herramienta que se utiliza mucho en el área agrícola con el objetivo principal de triturar alguna cosa, por lo general, cereales granos, con el fin de co…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_molinos_emapa_4475caba/metadata.json"
    title: "Metadatos de geonode:molinos_emapa_4475caba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_molinos_emapa_4475caba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Molinos EMAPA (2017)"
    alt_label:
      - "geonode:molinos_emapa_4475caba"
      - "geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3660
      sha256: "fbd12523d8d9d096636892c83d578df9d9befc2d69ee2b50c0c55269c2ebce55"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2991
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19430
      sha256: "d02b2201d27a5fdb410f6b304cd77874610c927f630a785ada421ec08c0e58fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_molinos_emapa_4475caba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_molinos_emapa_4475caba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_molinos_emapa_4475caba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.187239, -19.039676, -62.561504, -16.482245]
---

# Localización de Molinos EMAPA (2017)

Localización de los molinos que administra la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional, los molinos es una herramienta que se utiliza mucho en el área agrícola con el objetivo principal de triturar alguna cosa, por lo general, cereales granos, con el fin de convertirlos en harina, información actualizada a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:molinos_emapa_4475caba`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.187239, -19.039676, -62.561504, -16.482245]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_molinos_emapa_4475caba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_molinos_emapa_4475caba`).
[^metadata]: Metadatos de geonode:molinos_emapa_4475caba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_molinos_emapa_4475caba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_molinos_emapa_4475caba/datapackage.json`).
