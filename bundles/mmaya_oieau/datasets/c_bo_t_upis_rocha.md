---
type: "Dataset"
title: "BO_UP_Infraestructuras Rocha"
description: "Capa vectorial c_bo:t_upis_Rocha de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_rocha/metadata.json"
    title: "Metadatos de c_bo:t_upis_Rocha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_rocha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_UP_Infraestructuras Rocha"
    alt_label:
      - "c_bo:t_upis_Rocha"
      - "geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 237793
      sha256: "8b844e86458e6c0b3a3d1bdc945c3889b47c592d013357a2b694f44c1dc46827"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3296374
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100314
      sha256: "7e1057a280b64c120a09ddae96bc5db6a0804b1618d26c6b7781a1d8c5a0101e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_rocha/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_rocha/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_rocha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.473993, -17.824284, -65.606101, -17.238072]
---

# BO_UP_Infraestructuras Rocha

Capa vectorial c_bo:t_upis_Rocha de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:t_upis_Rocha`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3548
- **Extensión WGS84:** `[-66.473993, -17.824284, -65.606101, -17.238072]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_rocha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_upis_rocha`).
[^metadata]: Metadatos de c_bo:t_upis_Rocha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_rocha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_upis_rocha/datapackage.json`).
