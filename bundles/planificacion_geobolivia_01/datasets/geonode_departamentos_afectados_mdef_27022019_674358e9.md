---
type: "Dataset"
title: "Departamentos afectados MDEF 27/02/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_27022019_674358e9/metadata.json"
    title: "Metadatos de geonode:departamentos_afectados_mdef_27022019_674358e9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_27022019_674358e9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Departamentos afectados MDEF 27/02/2019"
    alt_label:
      - "geonode:departamentos_afectados_mdef_27022019_674358e9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1759626
      sha256: "0d336ff651a7e755ce32bd8e9582224cae1065f00f13c7c184ffbe8e698967eb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4919160
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 194832
      sha256: "4cbaf3c00da78b3148214b8aa9ea2469b0657471af497ffe95f6f4851e068fec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_27022019_674358e9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_27022019_674358e9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_27022019_674358e9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Departamentos afectados MDEF 27/02/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:departamentos_afectados_mdef_27022019_674358e9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_27022019_674358e9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_27022019_674358e9`).
[^metadata]: Metadatos de geonode:departamentos_afectados_mdef_27022019_674358e9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_27022019_674358e9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_27022019_674358e9/datapackage.json`).
