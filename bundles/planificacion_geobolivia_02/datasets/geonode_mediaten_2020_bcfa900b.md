---
type: "Dataset"
title: "Líneas de Media Tensión 2020, Bolivia"
description: "Información geoespacial de las líneas de Media Tensión del Sistema Interconectado Nacional (SIN) y los Sistemas Aislados. Elaborado por el Viceministerio de Electricidad y Energías Alternativas (VMEEA), mediante la solicitud a las Empresas Distribuidoras y Cooperativas, a diciembre del año 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2020_bcfa900b/metadata.json"
    title: "Metadatos de geonode:mediaten_2020_bcfa900b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2020_bcfa900b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Media Tensión 2020, Bolivia"
    alt_label:
      - "geonode:mediaten_2020_bcfa900b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15152536
      sha256: "b9e968a38dbdebf518d702fe0ba4af714cd479a1f86547d2523280e954e48b2d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39991400
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3417937
      sha256: "8346e0d0422e237ed0f6077ec0f2c7c6a3edf3b3e9f3d490634e0181a4dde062"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2020_bcfa900b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2020_bcfa900b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2020_bcfa900b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.593128, -22.865041, -57.700456, -10.522061]
---

# Líneas de Media Tensión 2020, Bolivia

Información geoespacial de las líneas de Media Tensión del Sistema Interconectado Nacional (SIN) y los Sistemas Aislados. Elaborado por el Viceministerio de Electricidad y Energías Alternativas (VMEEA), mediante la solicitud a las Empresas Distribuidoras y Cooperativas, a diciembre del año 2020.

## Ficha técnica

- **Capa original:** `geonode:mediaten_2020_bcfa900b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 730
- **Extensión WGS84:** `[-69.593128, -22.865041, -57.700456, -10.522061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2020_bcfa900b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mediaten_2020_bcfa900b`).
[^metadata]: Metadatos de geonode:mediaten_2020_bcfa900b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2020_bcfa900b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mediaten_2020_bcfa900b/datapackage.json`).
