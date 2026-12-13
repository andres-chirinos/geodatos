---
type: "Dataset"
title: "BO_MO_Rocha monitoring stations"
description: "Capa vectorial c_bo:t_mostation_Rocha de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_rocha/metadata.json"
    title: "Metadatos de c_bo:t_mostation_Rocha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_rocha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_MO_Rocha monitoring stations"
    alt_label:
      - "c_bo:t_mostation_Rocha"
      - "geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 255503
      sha256: "d2cf82fa2380c27a225b42c8df6e3dfac7fbfa8b60ea9fca97820c96a8d72341"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3784587
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 104101
      sha256: "ddce47ce6123ca11ac47ce5db75bb47787d1c3e0411030a8619194c2abdbce11"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_rocha/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_rocha/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_rocha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.464784, -17.669548, -65.627435, -17.239512]
---

# BO_MO_Rocha monitoring stations

Capa vectorial c_bo:t_mostation_Rocha de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:t_mostation_Rocha`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4256
- **Extensión WGS84:** `[-66.464784, -17.669548, -65.627435, -17.239512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_rocha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_rocha`).
[^metadata]: Metadatos de c_bo:t_mostation_Rocha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_rocha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_rocha/datapackage.json`).
