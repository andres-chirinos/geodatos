---
type: "Dataset"
title: "OMVS_ENV_Problèmes_piscicoles"
description: "Capa vectorial omvs:OMVS_ENV_Problèmes_piscicoles de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_probl_mes_piscicoles/metadata.json"
    title: "Metadatos de omvs:OMVS_ENV_Problèmes_piscicoles en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_probl_mes_piscicoles/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_ENV_Problèmes_piscicoles"
    alt_label:
      - "omvs:OMVS_ENV_Problèmes_piscicoles"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1784
      sha256: "6df4dc4358211fd98a3cd2e9a210344222b6a0513981bf5fe697e1409e3b0ec8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1274
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17412
      sha256: "d9b40dfba2360b0f85d444e0d7a67ac01f5b5568f8bcf68c2cf0947f10b14403"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_probl_mes_piscicoles/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_probl_mes_piscicoles/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_probl_mes_piscicoles/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.464628, 14.773981, -11.056121, 16.618294]
---

# OMVS_ENV_Problèmes_piscicoles

Capa vectorial omvs:OMVS_ENV_Problèmes_piscicoles de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_ENV_Problèmes_piscicoles`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-16.464628, 14.773981, -11.056121, 16.618294]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_probl_mes_piscicoles/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_probl_mes_piscicoles`).
[^metadata]: Metadatos de omvs:OMVS_ENV_Problèmes_piscicoles en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_probl_mes_piscicoles/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_probl_mes_piscicoles/datapackage.json`).
