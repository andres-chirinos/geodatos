---
type: "Dataset"
title: "Producción de Amaranto en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en la zona de los Yungas del Norte, al sur-este principalmente. Otra zona con potencial productivo se ubica al norte de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amaranto_65fe2607/metadata.json"
    title: "Metadatos de geonode:amaranto_65fe2607 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amaranto_65fe2607/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Amaranto en el Departamento de La Paz"
    alt_label:
      - "geonode:amaranto_65fe2607"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 258204
      sha256: "d79d85d89030e7c2d7e8ad6cb11e87dbb4f6903721995e41966c17f17766d464"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 519565
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71009
      sha256: "9a43a9a6257db04a1ad53a152dc281e4d34e39120e2eda4d01b13c7c112cef33"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amaranto_65fe2607/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amaranto_65fe2607/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amaranto_65fe2607/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -13.950867]
---

# Producción de Amaranto en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en la zona de los Yungas del Norte, al sur-este principalmente. Otra zona con potencial productivo se ubica al norte de la zona de los Yungas del Norte. Los municipios de Irupana e Inquisivi, representan los municipios con mayor producción de Amaranto, haciendo el 98,01 % del total.

## Ficha técnica

- **Capa original:** `geonode:amaranto_65fe2607`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -13.950867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amaranto_65fe2607/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amaranto_65fe2607`).
[^metadata]: Metadatos de geonode:amaranto_65fe2607 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amaranto_65fe2607/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amaranto_65fe2607/datapackage.json`).
