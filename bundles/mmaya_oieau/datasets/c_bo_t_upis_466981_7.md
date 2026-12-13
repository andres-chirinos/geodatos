---
type: "Dataset"
title: "BO_UP_466981-7"
description: "Capa vectorial c_bo:t_upis_466981-7 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_466981_7/metadata.json"
    title: "Metadatos de c_bo:t_upis_466981-7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_466981_7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_UP_466981-7"
    alt_label:
      - "c_bo:t_upis_466981-7"
      - "geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17248
      sha256: "57893742aeb6682f8d7e94efa38e3c352a84b4cb4c8d6042c39faabf83b1c54d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 148218
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25657
      sha256: "d7ad57428350989e3610d13562dc630608163da662ef6ff93e396ea9a0b9ffd6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_466981_7/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_466981_7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_466981_7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.238975, -17.420699, -66.144482, -17.271411]
---

# BO_UP_466981-7

Capa vectorial c_bo:t_upis_466981-7 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:t_upis_466981-7`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 161
- **Extensión WGS84:** `[-66.238975, -17.420699, -66.144482, -17.271411]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_466981_7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_upis_466981_7`).
[^metadata]: Metadatos de c_bo:t_upis_466981-7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_466981_7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_466981_7/datapackage.json`).
