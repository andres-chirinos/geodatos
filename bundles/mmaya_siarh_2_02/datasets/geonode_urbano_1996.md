---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Crecimiento Urbano 1996"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la georreferenciación del crecimiento urbano del año 1996 en la cuenca, en el área del Plan Director de la Cuenca del Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1996/metadata.json"
    title: "Metadatos de geonode:urbano_1996 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1996/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Crecimiento Urbano 1996"
    alt_label:
      - "geonode:urbano_1996"
      - "geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22418
      sha256: "51859ea0681657a986077b13e56d2d8bb26b269b061ce768d2af50a0cacf3708"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50247
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34295
      sha256: "3850c75d6b0b07acb2f7665597c2f98bb04ca4e08a5e4c618f5f860872e61995"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1996/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1996/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1996/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.360923, -17.821472, -65.719986, -17.330531]
---

# Plan Director Cuenca Río Rocha – Crecimiento Urbano 1996

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la georreferenciación del crecimiento urbano del año 1996 en la cuenca, en el área del Plan Director de la Cuenca del Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:urbano_1996`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-66.360923, -17.821472, -65.719986, -17.330531]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1996/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_urbano_1996`).
[^metadata]: Metadatos de geonode:urbano_1996 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1996/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_urbano_1996/datapackage.json`).
