---
type: "Dataset"
title: "KE_SW_mini_basin_modele_hydro"
description: "Capa vectorial c_ke:hec-hms-mini de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_mini/metadata.json"
    title: "Metadatos de c_ke:hec-hms-mini en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_mini/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "KE_SW_mini_basin_modele_hydro"
    alt_label:
      - "c_ke:hec-hms-mini"
      - "geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 417888
      sha256: "fba59aa75df39626e86e561ece2567c8d705fab928ee9a659d22b3367925f0ee"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4805904
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 250542
      sha256: "7ca3fcd2bd386120a92d1d15a24ff703a4548c2f4138cee7f7c87b8a13ff0a50"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_mini/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_mini/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_mini/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [35.529583, -0.443459, 36.466267, 0.870139]
---

# KE_SW_mini_basin_modele_hydro

Capa vectorial c_ke:hec-hms-mini de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_ke:hec-hms-mini`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini)[^archive]
- **Fecha de archivado:** `2026-06-06`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 101
- **Extensión WGS84:** `[35.529583, -0.443459, 36.466267, 0.870139]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_mini/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_mini`).
[^metadata]: Metadatos de c_ke:hec-hms-mini en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_mini/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_mini/datapackage.json`).
