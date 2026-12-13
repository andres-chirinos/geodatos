---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Riesgos de Inundación"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las áreas con riesgo de inundación, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vinunda"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vinunda)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vinunda/metadata.json"
    title: "Metadatos de geonode:vinunda en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vinunda/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Riesgos de Inundación"
    alt_label:
      - "geonode:vinunda"
      - "geodatosbolivia_mmaya_siarh_2_geonode_vinunda"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vinunda/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 136213
      sha256: "e4ce66609ca98f9881117553bb0a0fd97eef05281dab96c0a0707a0c47777a5a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vinunda/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 365822
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vinunda/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72630
      sha256: "fc83945f62bdd2ad9e25f5dbbc443bd9716cc1c3b88d6476de236c5abaae2f4b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vinunda/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vinunda/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vinunda/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.716192, -19.388909, -66.8253, -17.572533]
---

# Plan Director Cuenca Lago Poopó - Riesgos de Inundación

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las áreas con riesgo de inundación, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:vinunda`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_vinunda`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vinunda)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 131
- **Extensión WGS84:** `[-67.716192, -19.388909, -66.8253, -17.572533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vinunda/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vinunda) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vinunda`).
[^metadata]: Metadatos de geonode:vinunda en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vinunda/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vinunda/datapackage.json`).
