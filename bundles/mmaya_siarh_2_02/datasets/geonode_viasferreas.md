---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Vía Férrea"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la información relevante de las vias ferreas en la cuenca, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_viasferreas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_viasferreas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_viasferreas/metadata.json"
    title: "Metadatos de geonode:viasferreas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_viasferreas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Vía Férrea"
    alt_label:
      - "geonode:viasferreas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_viasferreas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_viasferreas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3362
      sha256: "0bbe7c0581ae32eaee3f3b6b112eff78805da8d5b8ab5954639a17926b6db72a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_viasferreas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1734
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_viasferreas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20127
      sha256: "0f92dd86d5e4ef1be2f26964ab72020e075a204a5080159690dd69e260e4300e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_viasferreas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_viasferreas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_viasferreas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.719655, -18.200775, -65.173463, -17.821249]
---

# Plan Director Cuenca Río Mizque - Vía Férrea

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la información relevante de las vias ferreas en la cuenca, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:viasferreas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_viasferreas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_viasferreas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.719655, -18.200775, -65.173463, -17.821249]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_viasferreas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_viasferreas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_viasferreas`).
[^metadata]: Metadatos de geonode:viasferreas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_viasferreas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_viasferreas/datapackage.json`).
