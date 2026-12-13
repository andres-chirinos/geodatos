---
type: "Dataset"
title: "Municipios declarados MDEF 19/02/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_19022019_9e4bdde4/metadata.json"
    title: "Metadatos de geonode:municipios_declarados_mdef_19022019_9e4bdde4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_19022019_9e4bdde4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios declarados MDEF 19/02/2019"
    alt_label:
      - "geonode:municipios_declarados_mdef_19022019_9e4bdde4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1867342
      sha256: "d9d687344a6a66b5ffe4df3e61587d702fad6fd4af1f0f4e15cc68f9c43befe9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4553363
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 194701
      sha256: "6fcbb193fc2076e51962003c81e468a0be0974ad49c46b586d653a5d9909b1ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_19022019_9e4bdde4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_19022019_9e4bdde4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_19022019_9e4bdde4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.324452, -22.882762, -62.260665, -11.849681]
---

# Municipios declarados MDEF 19/02/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_declarados_mdef_19022019_9e4bdde4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 54
- **Extensión WGS84:** `[-69.324452, -22.882762, -62.260665, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_19022019_9e4bdde4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_mdef_19022019_9e4bdde4`).
[^metadata]: Metadatos de geonode:municipios_declarados_mdef_19022019_9e4bdde4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_19022019_9e4bdde4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_mdef_19022019_9e4bdde4/datapackage.json`).
