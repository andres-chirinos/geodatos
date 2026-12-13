---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Ecorregiones"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la informacion relevante de unidades geográficas con flora, fauna y ecosistemas característicos de la cuenca Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones_poopo/metadata.json"
    title: "Metadatos de geonode:ecorregiones_poopo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones_poopo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Ecorregiones"
    alt_label:
      - "geonode:ecorregiones_poopo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 127227
      sha256: "282cc4a11dab35b0502bfa7699477cedf200640f61ebffe2770440f20862aa70"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 358375
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66684
      sha256: "66a7e969ea50316a5eeaf192ed8fe2e5bfce7c4ab2881c5c3d1256c6c5f853c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones_poopo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones_poopo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones_poopo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.063776, -20.015099, -66.343821, -17.134192]
---

# Plan Director Cuenca Lago Poopó - Ecorregiones

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la informacion relevante de  unidades geográficas con flora, fauna y ecosistemas característicos de la  cuenca Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:ecorregiones_poopo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.063776, -20.015099, -66.343821, -17.134192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones_poopo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones_poopo`).
[^metadata]: Metadatos de geonode:ecorregiones_poopo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones_poopo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones_poopo/datapackage.json`).
