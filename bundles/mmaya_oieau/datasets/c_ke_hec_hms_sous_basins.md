---
type: "Dataset"
title: "KE_SW_sous_basin_modele_hydro"
description: "Capa vectorial c_ke:hec-hms-sous_basins de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_sous_basins/metadata.json"
    title: "Metadatos de c_ke:hec-hms-sous_basins en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_sous_basins/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "KE_SW_sous_basin_modele_hydro"
    alt_label:
      - "c_ke:hec-hms-sous_basins"
      - "geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 137164
      sha256: "b7c7219acbb2b2b6016312a2a4a0ac8176a2b4a5ae40377140099aef074e837f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1271773
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80197
      sha256: "2b5632ef43cab476f6ccfcc9be6263c5f83cfa016d216b2b944c20edc91088c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_sous_basins/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_sous_basins/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_sous_basins/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [35.529583, -0.443459, 36.466267, 0.870139]
---

# KE_SW_sous_basin_modele_hydro

Capa vectorial c_ke:hec-hms-sous_basins de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_ke:hec-hms-sous_basins`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins)[^archive]
- **Fecha de archivado:** `2026-06-06`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 7
- **Extensión WGS84:** `[35.529583, -0.443459, 36.466267, 0.870139]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_sous_basins/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_ke_hec_hms_sous_basins`).
[^metadata]: Metadatos de c_ke:hec-hms-sous_basins en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_sous_basins/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_ke_hec_hms_sous_basins/datapackage.json`).
