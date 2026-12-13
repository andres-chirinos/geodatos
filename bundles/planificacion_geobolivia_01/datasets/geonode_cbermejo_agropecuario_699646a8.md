---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Proyectos Agropecuarios, Bolivia"
description: "Información geoespacial de los 47 proyectos agropecuarios realizados en el Cuenca del Río Bermejo del departamento de Tarija, desde 2010 al 2017, son parte del Programa Empoderar del Viceministerio de Desarrollo Rural y Agropecuario (VDRA), los tipos de producción son: Agrario, Apicultor, Avicultor…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_agropecuario_699646a8/metadata.json"
    title: "Metadatos de geonode:cbermejo_agropecuario_699646a8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_agropecuario_699646a8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Proyectos Agropecuarios, Bolivia"
    alt_label:
      - "geonode:cbermejo_agropecuario_699646a8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10671
      sha256: "0d26d0d301a8553a00bb085d29c67ea67ce83b654e2cfab1b16da95c20a80339"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28688
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31637
      sha256: "0596bfce6f4d4c59bdcca87ed03f0048f6a4121fe11fa79699dd1a1d2c55bf93"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_agropecuario_699646a8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_agropecuario_699646a8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_agropecuario_699646a8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.883667, -22.357309, -63.925098, -21.285839]
---

# Plan Director Cuenca Río Bermejo - Proyectos Agropecuarios, Bolivia

Información geoespacial de los 47 proyectos agropecuarios realizados en el Cuenca del Río Bermejo del departamento de Tarija, desde 2010 al 2017, son parte del Programa Empoderar del Viceministerio de Desarrollo Rural y Agropecuario (VDRA), los tipos de producción son: Agrario, Apicultor, Avicultor, Floricultura, Pecuario, Piscicultor y otros. Información obtenida del del Viceministerio de Recursos Hídricos y Riego, ha agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_agropecuario_699646a8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-64.883667, -22.357309, -63.925098, -21.285839]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_agropecuario_699646a8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cbermejo_agropecuario_699646a8`).
[^metadata]: Metadatos de geonode:cbermejo_agropecuario_699646a8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_agropecuario_699646a8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cbermejo_agropecuario_699646a8/datapackage.json`).
