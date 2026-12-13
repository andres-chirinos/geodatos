---
type: "Dataset"
title: "Control Fronterizo Sudamérica COSIPLAN (2015)"
description: "Puntos que representan la ubicación geográfica de instalaciones establecidas y reconocidas oficialmente como puestos de control de gobierno donde se regula la entrada y salida de personas y bienes de un país. Entre otra información contiene: nombre, habilitación, tipo de tráfico permitido, paso de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_control_fronterizo_1687ed5c/metadata.json"
    title: "Metadatos de geonode:control_fronterizo_1687ed5c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_control_fronterizo_1687ed5c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Control Fronterizo Sudamérica COSIPLAN (2015)"
    alt_label:
      - "geonode:control_fronterizo_1687ed5c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42952
      sha256: "7824e025f7ab6c8d87d3dfffe2925d1b7522958001342d6f34feb2e4e851025c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 276559
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47820
      sha256: "8f656b4d49477154f7103f1ae4336c77db8276b514670bbcaea04b1e3dcc9a21"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_control_fronterizo_1687ed5c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_control_fronterizo_1687ed5c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_control_fronterizo_1687ed5c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.398023, -54.833333, -34.82725, 11.850427]
---

# Control Fronterizo Sudamérica COSIPLAN (2015)

Puntos que representan la ubicación geográfica de instalaciones establecidas y reconocidas oficialmente como puestos de control de gobierno donde se regula la entrada y salida de personas y bienes de un país. Entre otra información contiene: nombre, habilitación, tipo de tráfico permitido, paso de frontera asociado.

## Ficha técnica

- **Capa original:** `geonode:control_fronterizo_1687ed5c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 643
- **Extensión WGS84:** `[-80.398023, -54.833333, -34.82725, 11.850427]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_control_fronterizo_1687ed5c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_control_fronterizo_1687ed5c`).
[^metadata]: Metadatos de geonode:control_fronterizo_1687ed5c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_control_fronterizo_1687ed5c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_control_fronterizo_1687ed5c/datapackage.json`).
