---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu – Municipios, Bolivia"
description: "Información geoespacial de los 10 municipios que conforman la cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_municipios_d73d7874/metadata.json"
    title: "Metadatos de geonode:criocachimayu_municipios_d73d7874 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_municipios_d73d7874/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu – Municipios, Bolivia"
    alt_label:
      - "geonode:criocachimayu_municipios_d73d7874"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 317936
      sha256: "b6be83bf8735900fcc931e050ded5ce2c73bfe0741e9a246d786a83382025db8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 956035
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 92855
      sha256: "afbebdb435570480623165a0a714a94a03160ff6f4b839cfe5c3e06291556f38"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_municipios_d73d7874/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_municipios_d73d7874/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_municipios_d73d7874/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.32676, -19.642438, -64.83838, -18.347009]
---

# Plan Director Cuenca Río Cachimayu – Municipios, Bolivia

Información geoespacial de los 10 municipios que conforman la cuenca del río Cachimayu. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:criocachimayu_municipios_d73d7874`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-66.32676, -19.642438, -64.83838, -18.347009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_municipios_d73d7874/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criocachimayu_municipios_d73d7874`).
[^metadata]: Metadatos de geonode:criocachimayu_municipios_d73d7874 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_municipios_d73d7874/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criocachimayu_municipios_d73d7874/datapackage.json`).
