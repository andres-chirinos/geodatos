---
type: "Dataset"
title: "KE_MO_Hydroweb theia points"
description: "Capa vectorial c_ke:t_mostation de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_mostation"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_t_mostation)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_mostation/metadata.json"
    title: "Metadatos de c_ke:t_mostation en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_mostation/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "KE_MO_Hydroweb theia points"
    alt_label:
      - "c_ke:t_mostation"
      - "geodatosbolivia_mmaya_oieau_c_ke_t_mostation"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_mostation/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6646
      sha256: "20eb637641e55bb507c5c73cd78a9a2a5850078f31ecbd946824b18322be2cec"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_mostation/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18116
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_t_mostation/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20363
      sha256: "92050e84123a9d4905ea761438dc18ee6014120d2bfe94ce9224fff0d213347a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_mostation/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_mostation/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_mostation/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [35.9361, -3.1186, 41.8254, 4.2529]
---

# KE_MO_Hydroweb theia points

Capa vectorial c_ke:t_mostation de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_ke:t_mostation`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_ke_t_mostation`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_mostation)[^archive]
- **Fecha de archivado:** `2026-05-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[35.9361, -3.1186, 41.8254, 4.2529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_mostation/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_t_mostation) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_t_mostation`).
[^metadata]: Metadatos de c_ke:t_mostation en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_mostation/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_t_mostation/datapackage.json`).
