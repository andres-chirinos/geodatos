---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Proyectos Cosecha de Agua"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de los proyectos cosecha de agua con el apoyo de la cooperación Italia y Banco Mundial, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_cosecha_agua_italia_banco_mundial/metadata.json"
    title: "Metadatos de geonode:poopo_cosecha_agua_italia_banco_mundial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_cosecha_agua_italia_banco_mundial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Proyectos Cosecha de Agua"
    alt_label:
      - "geonode:poopo_cosecha_agua_italia_banco_mundial"
      - "geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9367
      sha256: "d1fe0a7c6d26c918a950ef70056664b6aea0850325b70db0d4a70973e0ea42da"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35439
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28653
      sha256: "9ae78231f834bece4fe683edd974118bdb45e93cb5c5e4a059be6547891123ee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_cosecha_agua_italia_banco_mundial/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_cosecha_agua_italia_banco_mundial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_cosecha_agua_italia_banco_mundial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.985767, -19.977508, -66.580275, -17.502498]
---

# Plan Director Cuenca Lago Poopó - Proyectos Cosecha de Agua

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de los proyectos cosecha de agua con el apoyo de la cooperación Italia y Banco Mundial, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:poopo_cosecha_agua_italia_banco_mundial`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 92
- **Extensión WGS84:** `[-67.985767, -19.977508, -66.580275, -17.502498]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_cosecha_agua_italia_banco_mundial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_cosecha_agua_italia_banco_mundial`).
[^metadata]: Metadatos de geonode:poopo_cosecha_agua_italia_banco_mundial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_cosecha_agua_italia_banco_mundial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_cosecha_agua_italia_banco_mundial/datapackage.json`).
