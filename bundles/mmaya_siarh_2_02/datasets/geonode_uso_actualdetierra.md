---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Uso Actual de Tierra"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la informacion del uso actual de la tierra, en el marco del Plan Director Cuenca Rio Rocha."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uso_actualdetierra/metadata.json"
    title: "Metadatos de geonode:uso_actualdetierra en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uso_actualdetierra/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Uso Actual de Tierra"
    alt_label:
      - "geonode:uso_actualdetierra"
      - "geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 465118
      sha256: "b6d024bc77289b1db263118f808a034f05475edd24456bd09035407957573218"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1525797
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 279975
      sha256: "06d946ef03df594a9cfa643b194c382161db1882a09ed4785812cfd831cb0d03"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uso_actualdetierra/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uso_actualdetierra/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uso_actualdetierra/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.537152, -17.870166, -65.58012, -17.231791]
---

# Plan Director Cuenca Río Rocha - Uso Actual de Tierra

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la informacion del uso actual de la tierra, en el marco del Plan Director Cuenca Rio Rocha.

## Ficha técnica

- **Capa original:** `geonode:uso_actualdetierra`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 461
- **Extensión WGS84:** `[-66.537152, -17.870166, -65.58012, -17.231791]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uso_actualdetierra/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uso_actualdetierra`).
[^metadata]: Metadatos de geonode:uso_actualdetierra en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uso_actualdetierra/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uso_actualdetierra/datapackage.json`).
