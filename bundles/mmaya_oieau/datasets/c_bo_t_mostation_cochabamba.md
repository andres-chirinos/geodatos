---
type: "Dataset"
title: "BO_MO_Cochabamba monitoring stations"
description: "Capa vectorial c_bo:t_mostation_Cochabamba de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_cochabamba/metadata.json"
    title: "Metadatos de c_bo:t_mostation_Cochabamba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_cochabamba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_MO_Cochabamba monitoring stations"
    alt_label:
      - "c_bo:t_mostation_Cochabamba"
      - "geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 260983
      sha256: "6a9010e2a0e9aae1447b6b4dd850e84bf5f660f33ea88d9af78a375a3f35d74d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3851133
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87465
      sha256: "43e51486ef8b79b008a9bde133d7f759c409c5a2c5d124f1cab9ac40970d8c1d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_cochabamba/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_cochabamba/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_cochabamba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.843811, -18.230355, -64.711, -15.97]
---

# BO_MO_Cochabamba monitoring stations

Capa vectorial c_bo:t_mostation_Cochabamba de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:t_mostation_Cochabamba`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4303
- **Extensión WGS84:** `[-66.843811, -18.230355, -64.711, -15.97]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_cochabamba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_cochabamba`).
[^metadata]: Metadatos de c_bo:t_mostation_Cochabamba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_cochabamba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_cochabamba/datapackage.json`).
