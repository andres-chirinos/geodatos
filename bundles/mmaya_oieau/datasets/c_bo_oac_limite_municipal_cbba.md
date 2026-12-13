---
type: "Dataset"
title: "OAC_AD_Limites_municipales_departement"
description: "Capa vectorial c_bo_oac:Limite_municipal_cbba de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_municipal_cbba/metadata.json"
    title: "Metadatos de c_bo_oac:Limite_municipal_cbba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_municipal_cbba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_AD_Limites_municipales_departement"
    alt_label:
      - "c_bo_oac:Limite_municipal_cbba"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 654190
      sha256: "9f8abdc0ca92ceb90478fe7e6c036a69c328433e01c82befed31c0f3d8f10aa0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1963766
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180539
      sha256: "0b05e60d64aebe38152bbeeca2f66b4495d91e863948d2c6cdb813aab59903b8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_municipal_cbba/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_municipal_cbba/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_municipal_cbba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.005947, -18.681702, -64.188284, -15.702382]
---

# OAC_AD_Limites_municipales_departement

Capa vectorial c_bo_oac:Limite_municipal_cbba de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:Limite_municipal_cbba`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-67.005947, -18.681702, -64.188284, -15.702382]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_municipal_cbba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_limite_municipal_cbba`).
[^metadata]: Metadatos de c_bo_oac:Limite_municipal_cbba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_municipal_cbba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_limite_municipal_cbba/datapackage.json`).
