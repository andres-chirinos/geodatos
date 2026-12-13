---
type: "Dataset"
title: "Municipios afectados MDEF 19/02/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_19022019_ed31cf6d/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_19022019_ed31cf6d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_19022019_ed31cf6d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios afectados MDEF 19/02/2019"
    alt_label:
      - "geonode:municipios_afectados_mdef_19022019_ed31cf6d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1747613
      sha256: "e5d71d6bfe6b50b0b33c93b83957efbbcf573113902ea324948b0fe1cc58e917"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4206988
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 173709
      sha256: "ec0498cd8ebbf6dd4813b7dda68d1287a58961f72931624479dc47cfae51de16"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_19022019_ed31cf6d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_19022019_ed31cf6d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_19022019_ed31cf6d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.067908, -22.56565, -62.807479, -11.849681]
---

# Municipios afectados MDEF 19/02/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_19022019_ed31cf6d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-69.067908, -22.56565, -62.807479, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_19022019_ed31cf6d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_19022019_ed31cf6d`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_19022019_ed31cf6d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_19022019_ed31cf6d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_19022019_ed31cf6d/datapackage.json`).
