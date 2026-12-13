---
type: "Dataset"
title: "Líneas de Media Tensión 2019, Bolivia"
description: "Información geoespacial de las líneas de Media Tensión del Sistema Interconectado Nacional (SIN) y los Sistemas Aislados. Elaborado por el Viceministerio de Electricidad y Energías Alternativas (VMEEA), mediante la solicitud a las Empresas Distribuidoras y Cooperativas, para el año 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2019_31b5c5bc/metadata.json"
    title: "Metadatos de geonode:mediaten_2019_31b5c5bc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2019_31b5c5bc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Media Tensión 2019, Bolivia"
    alt_label:
      - "geonode:mediaten_2019_31b5c5bc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14890578
      sha256: "c209a56f1b4be617e8c9c5a6d962ea5b8c8c552e322c24e905c5c9d5404bd7ef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39209862
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3297276
      sha256: "32e2c4399435eb7fe8b389492bf21155e91473ec9818cfb9816a238cd3e8c21b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2019_31b5c5bc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2019_31b5c5bc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2019_31b5c5bc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.593128, -22.864116, -57.700456, -10.522061]
---

# Líneas de Media Tensión 2019, Bolivia

Información geoespacial de las líneas de Media Tensión del Sistema Interconectado Nacional (SIN) y los Sistemas Aislados. Elaborado por el Viceministerio de Electricidad y Energías Alternativas (VMEEA), mediante la solicitud a las Empresas Distribuidoras y Cooperativas, para el año 2019.

## Ficha técnica

- **Capa original:** `geonode:mediaten_2019_31b5c5bc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 515
- **Extensión WGS84:** `[-69.593128, -22.864116, -57.700456, -10.522061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2019_31b5c5bc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2019_31b5c5bc`).
[^metadata]: Metadatos de geonode:mediaten_2019_31b5c5bc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2019_31b5c5bc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2019_31b5c5bc/datapackage.json`).
