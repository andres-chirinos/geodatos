---
type: "Dataset"
title: "Puentes - ABC - 2012"
description: "Información geográfica de los puentes de la gestión 2012 de la Administradora Boliviana de Carreteras (ABC)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puestes_abc_2012_8648be91/metadata.json"
    title: "Metadatos de geonode:puestes_abc_2012_8648be91 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puestes_abc_2012_8648be91/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puentes - ABC - 2012"
    alt_label:
      - "geonode:puestes_abc_2012_8648be91"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59049
      sha256: "a08e2b982a3bd7dbe5879d939ed62dba4ce84d9a5b48674bf736dda1a58e7bbe"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 310454
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56502
      sha256: "29ee9bb042d7874d143979b58a6c0e14f0c2d7df0ff3b0242fc4e83e5f0fba47"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puestes_abc_2012_8648be91/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puestes_abc_2012_8648be91/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puestes_abc_2012_8648be91/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321333, -22.726172, -58.431194, -10.962194]
---

# Puentes - ABC - 2012

Información geográfica de los puentes de la gestión 2012 de la Administradora Boliviana de Carreteras (ABC)

## Ficha técnica

- **Capa original:** `geonode:puestes_abc_2012_8648be91`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 776
- **Extensión WGS84:** `[-69.321333, -22.726172, -58.431194, -10.962194]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puestes_abc_2012_8648be91/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puestes_abc_2012_8648be91`).
[^metadata]: Metadatos de geonode:puestes_abc_2012_8648be91 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puestes_abc_2012_8648be91/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puestes_abc_2012_8648be91/datapackage.json`).
