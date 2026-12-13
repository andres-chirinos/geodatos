---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Calidad de Agua"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación del monitoreo y la información relevante de la calidad de aguas (2002-2016), en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_calidaddeagua_simovh_2002_2016/metadata.json"
    title: "Metadatos de geonode:poopo_calidaddeagua_simovh_2002_2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_calidaddeagua_simovh_2002_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Calidad de Agua"
    alt_label:
      - "geonode:poopo_calidaddeagua_simovh_2002_2016"
      - "geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31381
      sha256: "706e41824a63c7754b6c388fbfbc364785b2ed5359b92278fd7bd9c58130140c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 197980
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26930
      sha256: "867e948382bcbaecab87186ce3ac1163f351d1fee597b0df6fe164ebbb2ac5af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_calidaddeagua_simovh_2002_2016/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_calidaddeagua_simovh_2002_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_calidaddeagua_simovh_2002_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.544528, -19.361899, -66.650635, -17.581429]
---

# Plan Director Cuenca Lago Poopó - Calidad de Agua

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación del monitoreo y la información relevante de la calidad de aguas (2002-2016), en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:poopo_calidaddeagua_simovh_2002_2016`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 158
- **Extensión WGS84:** `[-67.544528, -19.361899, -66.650635, -17.581429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_calidaddeagua_simovh_2002_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_calidaddeagua_simovh_2002_2016`).
[^metadata]: Metadatos de geonode:poopo_calidaddeagua_simovh_2002_2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_calidaddeagua_simovh_2002_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_calidaddeagua_simovh_2002_2016/datapackage.json`).
