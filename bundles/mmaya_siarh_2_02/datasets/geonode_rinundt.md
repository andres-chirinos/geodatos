---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Caudales de Crecida"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la información relevante de la determinación de las áreas potenciales de inundación para eventos de crecida con T=10, 50 y 100 años, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_rinundt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_rinundt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rinundt/metadata.json"
    title: "Metadatos de geonode:rinundt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rinundt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Caudales de Crecida"
    alt_label:
      - "geonode:rinundt"
      - "geodatosbolivia_mmaya_siarh_2_geonode_rinundt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_rinundt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 128582
      sha256: "394f2f65012b09d640cc34031c137d8c580957bc1b73ea6e7fdb3c9629f1167f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_rinundt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 322807
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_rinundt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49989
      sha256: "59758cb2419175f1803346fa7982166a9eb4f714756d1038ad91f5bb20524f39"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rinundt/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rinundt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rinundt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.401693, -18.664728, -64.277539, -17.910732]
---

# Plan Director Cuenca Río Mizque - Caudales de Crecida

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra la información relevante de la determinación de las áreas potenciales de inundación para eventos de
crecida con T=10, 50 y 100 años, en el marco del Plan Director de la Cuenca Río  Mizque.

## Ficha técnica

- **Capa original:** `geonode:rinundt`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_rinundt`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_rinundt)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.401693, -18.664728, -64.277539, -17.910732]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rinundt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_rinundt) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_rinundt`).
[^metadata]: Metadatos de geonode:rinundt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rinundt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rinundt/datapackage.json`).
