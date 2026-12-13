---
type: "Dataset"
title: "Localización Oficinas de la Agencia Estatal de Vivienda, Bolivia (2018)"
description: "Información geoespacial de la ubicación de las oficinas de la Agencia Estatal de Vivienda (AEVIVIENDA) en el territorio nacional. La AEVIVIENDA es una institución pública descentralizada y especializada en reducir el déficit habitacional, facilitando el derecho al acceso a una vivienda adecuada y a…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_agencia_vivienda2018_6bb02120/metadata.json"
    title: "Metadatos de geonode:oficinas_agencia_vivienda2018_6bb02120 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_agencia_vivienda2018_6bb02120/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Oficinas de la Agencia Estatal de Vivienda, Bolivia (2018)"
    alt_label:
      - "geonode:oficinas_agencia_vivienda2018_6bb02120"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4165
      sha256: "8de0de3c22b194b810ad7a1a0031d3c8ae6f6002c5d17870eff86b4f3f14ae81"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3673
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21764
      sha256: "e4bb7f649da6c189d7ebf3fc048af22c5636ec8e99855dbbdd409620edd47596"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_agencia_vivienda2018_6bb02120/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_agencia_vivienda2018_6bb02120/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_agencia_vivienda2018_6bb02120/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.76974, -21.53843, -63.21126, -11.03428]
---

# Localización Oficinas de la Agencia Estatal de Vivienda, Bolivia (2018)

Información geoespacial de la ubicación de las oficinas de la Agencia Estatal de Vivienda (AEVIVIENDA) en el territorio nacional. La AEVIVIENDA es una institución pública descentralizada y especializada en reducir el déficit habitacional, facilitando el derecho al acceso a una vivienda adecuada y asequible a los hogares bolivianos, ejecutando programas integrales concurrentes que construyen equidad social y calidad de vida. Datos actualizados hasta junio del 2018.

## Ficha técnica

- **Capa original:** `geonode:oficinas_agencia_vivienda2018_6bb02120`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.76974, -21.53843, -63.21126, -11.03428]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_agencia_vivienda2018_6bb02120/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oficinas_agencia_vivienda2018_6bb02120`).
[^metadata]: Metadatos de geonode:oficinas_agencia_vivienda2018_6bb02120 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_agencia_vivienda2018_6bb02120/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oficinas_agencia_vivienda2018_6bb02120/datapackage.json`).
