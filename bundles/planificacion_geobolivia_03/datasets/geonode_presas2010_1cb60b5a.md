---
type: "Dataset"
title: "Localización de presas en macrocuencas de Bolivia (2010)"
description: "Información geoespacial de la distribución y ubicación de presas, barreras fabricadas de piedra u hormigón destinados a embalsar el agua de los principales cauces de macrocuencas del territorio boliviano, cuya importancia es decisiva en la agricultura bajo riego, servicios de agua potable, generaci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_presas2010_1cb60b5a/metadata.json"
    title: "Metadatos de geonode:presas2010_1cb60b5a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_presas2010_1cb60b5a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de presas en macrocuencas de Bolivia (2010)"
    alt_label:
      - "geonode:presas2010_1cb60b5a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27901
      sha256: "b161612c0acf7d77d3fe30feb9ff04c5dcfbbe1bf4b60c9a6aac0d81784e8dfe"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 153219
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32323
      sha256: "2e3401882c328e5c95d86a8242d2872924668ac179d4994027054cb5d929aed7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_presas2010_1cb60b5a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_presas2010_1cb60b5a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_presas2010_1cb60b5a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7672, -21.898611, -60.6642, -16.1322]
---

# Localización de presas en macrocuencas de Bolivia (2010)

Información geoespacial de la distribución y ubicación de presas, barreras fabricadas de piedra u hormigón destinados a embalsar el agua de los principales cauces de macrocuencas del territorio boliviano, cuya importancia es decisiva en la agricultura bajo riego, servicios de agua potable, generación de energía hidroeléctrica, etc. Elaborado por el Viceministerio de recursos hídricos y riego (ARHR) y el Programa de Desarrollo Agropecuario Sustentable (PROAGRO) en el año 2010 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:presas2010_1cb60b5a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 287
- **Extensión WGS84:** `[-68.7672, -21.898611, -60.6642, -16.1322]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_presas2010_1cb60b5a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_presas2010_1cb60b5a`).
[^metadata]: Metadatos de geonode:presas2010_1cb60b5a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_presas2010_1cb60b5a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_presas2010_1cb60b5a/datapackage.json`).
