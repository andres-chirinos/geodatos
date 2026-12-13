---
type: "Dataset"
title: "Producción de Rábano en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existe en la Amazonia potencial de producción de este cultivo. Otra zona con potencial se ubica en una faja de municipios distribuidos desde la zona de los Yungas del Norte (centro), Valles Cer…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rabano_121f3a22/metadata.json"
    title: "Metadatos de geonode:rabano_121f3a22 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rabano_121f3a22/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Rábano en el Departamento de La Paz"
    alt_label:
      - "geonode:rabano_121f3a22"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 687970
      sha256: "12fd4ad6045800ebb8d45b4edfd28418b5494b03d81dd5ef5ff02bb1426d681d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1579961
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 112613
      sha256: "db160c534197c93fdb45f4dfac6b501a104ff56b4b1009c5ac6e5000c2a8fd58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rabano_121f3a22/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rabano_121f3a22/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rabano_121f3a22/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -11.849681]
---

# Producción de Rábano en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existe en la Amazonia potencial de producción de este cultivo. Otra zona con potencial se ubica en una faja de municipios distribuidos desde la zona de los Yungas del Norte (centro), Valles Cerrados (centro) y el Altiplano Central. El municipio de Mecapaca es el principal productor de rábano, tiene el 24% de la producción de este cultivo a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:rabano_121f3a22`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rabano_121f3a22/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rabano_121f3a22`).
[^metadata]: Metadatos de geonode:rabano_121f3a22 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rabano_121f3a22/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rabano_121f3a22/datapackage.json`).
