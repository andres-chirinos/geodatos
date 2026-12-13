---
type: "Dataset"
title: "Centros de atención presencial ENTEL S.A. (2022)"
description: "Información geográfica de las ubicaciones de los centros de atención presencial de ENTEL S.A. en Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/metadata.json"
    title: "Metadatos de geonode:pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de atención presencial ENTEL S.A. (2022)"
    alt_label:
      - "geonode:pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12479
      sha256: "83aa485454ce69e1287320ca8a483a5a88f318f60f26964371cfe57ffd828859"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42722
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25770
      sha256: "111e0bde897d0a95a7ea7f394fb93a00e322d24de620341e907b9698b81ab654"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.774249, -22.73413, -57.801591, -10.8115]
---

# Centros de atención presencial ENTEL S.A. (2022)

Información geográfica de las ubicaciones de los centros de atención presencial de ENTEL S.A. en Bolivia.

## Ficha técnica

- **Capa original:** `geonode:pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-68.774249, -22.73413, -57.801591, -10.8115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb`).
[^metadata]: Metadatos de geonode:pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_bde77592ca67370e03f7ded72bfd04a0_868b7ddb/datapackage.json`).
